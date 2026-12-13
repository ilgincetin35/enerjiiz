from io import BytesIO

from openpyxl import load_workbook
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.building import Building
from app.models.meter import Meter
from app.schemas.meter import BulkMeterErrorItem, BulkMeterUploadResponse, MeterCreate
from app.services.benchmark_service import refresh_efficiency_scores


def get_meter_by_subscriber_and_resource(
    db: Session, subscriber_no: str, resource_type
) -> Meter | None:
    clean_sub_no = subscriber_no.strip()
    res_value = resource_type.value if hasattr(resource_type, "value") else resource_type
    return (
        db.query(Meter)
        .filter(
            Meter.subscriber_no == clean_sub_no,
            Meter.resource_type == res_value,
        )
        .first()
    )


def list_meters(
    db: Session,
    building_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[Meter]:
    query = db.query(Meter)
    if building_id is not None:
        query = query.filter(Meter.building_id == building_id)
    return query.order_by(Meter.meter_id).offset(skip).limit(limit).all()


def get_meter_by_id(db: Session, meter_id: int) -> Meter | None:
    return db.query(Meter).filter(Meter.meter_id == meter_id).first()


def create_meter(db: Session, data) -> Meter:
    payload = data.model_dump() if hasattr(data, "model_dump") else dict(data)
    if "subscriber_no" in payload and isinstance(payload["subscriber_no"], str):
        payload["subscriber_no"] = payload["subscriber_no"].strip()
    meter = Meter(**payload)
    db.add(meter)
    db.commit()
    db.refresh(meter)
    return meter


def update_meter(db: Session, db_meter: Meter, data) -> Meter:
    payload = (
        data.model_dump(exclude_unset=True)
        if hasattr(data, "model_dump")
        else dict(data)
    )
    if "subscriber_no" in payload and isinstance(payload["subscriber_no"], str):
        payload["subscriber_no"] = payload["subscriber_no"].strip()
    for key, value in payload.items():
        setattr(db_meter, key, value)
    db.commit()
    refresh_efficiency_scores(db)
    db.refresh(db_meter)
    return db_meter


def delete_meter(db: Session, db_meter: Meter) -> None:
    db.delete(db_meter)
    db.commit()
    refresh_efficiency_scores(db)


def bulk_create_meters_from_excel(
    db: Session, file_bytes: bytes
) -> BulkMeterUploadResponse:
    try:
        wb = load_workbook(filename=BytesIO(file_bytes), data_only=True)
    except Exception as exc:
        raise ValueError("Excel dosyası okunamadı. Dosyanın .xlsx biçiminde olduğundan emin olun.") from exc
    ws = wb.active

    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return BulkMeterUploadResponse(
            total_rows=0,
            created_count=0,
            skipped_count=0,
            created_meters=[],
            errors=[],
        )

    headers = [
        str(h).strip().lower() if h is not None else ""
        for h in rows[0]
    ]
    required_cols = {"building_id", "subscriber_no", "resource_type"}
    if not required_cols.issubset(set(headers)):
        missing = sorted(required_cols - set(headers))
        raise ValueError(f"Dosyada şu sütunlar eksik: {', '.join(missing)}")

    idx_building = headers.index("building_id")
    idx_sub = headers.index("subscriber_no")
    idx_res = headers.index("resource_type")

    created_meters: list[Meter] = []
    errors: list[BulkMeterErrorItem] = []
    data_rows = rows[1:]

    for excel_row_num, row_vals in enumerate(data_rows, start=2):
        raw_b_id = row_vals[idx_building] if idx_building < len(row_vals) else None
        raw_sub = row_vals[idx_sub] if idx_sub < len(row_vals) else None
        raw_res = row_vals[idx_res] if idx_res < len(row_vals) else None

        if raw_b_id is None and raw_sub is None and raw_res is None:
            continue

        sub_str = str(raw_sub).strip() if raw_sub is not None else ""
        res_str = str(raw_res).strip().upper() if raw_res is not None else ""

        try:
            b_id = int(raw_b_id)
        except (TypeError, ValueError):
            errors.append(
                BulkMeterErrorItem(
                    row=excel_row_num,
                    subscriber_no=sub_str or None,
                    error="Geçersiz bina numarası.",
                )
            )
            continue

        if not sub_str or not res_str:
            errors.append(
                BulkMeterErrorItem(
                    row=excel_row_num,
                    subscriber_no=sub_str or None,
                    error="Abone numarası ve kaynak türü boş olamaz.",
                )
            )
            continue

        building = db.query(Building).filter(Building.building_id == b_id).first()
        if not building:
            errors.append(
                BulkMeterErrorItem(
                    row=excel_row_num,
                    subscriber_no=sub_str,
                    error=f"{b_id} numaralı bina bulunamadı.",
                )
            )
            continue

        existing = get_meter_by_subscriber_and_resource(db, sub_str, res_str)
        if existing:
            errors.append(
                BulkMeterErrorItem(
                    row=excel_row_num,
                    subscriber_no=sub_str,
                    error="Bu abone numarası ve kaynak türü zaten kayıtlı.",
                )
            )
            continue

        try:
            meter_payload = MeterCreate(
                building_id=b_id,
                subscriber_no=sub_str,
                resource_type=res_str,
            )
            meter = create_meter(db, meter_payload)
            created_meters.append(meter)
        except (IntegrityError, ValueError):
            db.rollback()
            errors.append(
                BulkMeterErrorItem(row=excel_row_num, subscriber_no=sub_str, error="Kayıt geçersiz; bilgileri kontrol edin.")
            )

    processed_count = len(created_meters) + len(errors)
    return BulkMeterUploadResponse(
        total_rows=processed_count,
        created_count=len(created_meters),
        skipped_count=len(errors),
        created_meters=created_meters,
        errors=errors,
    )
