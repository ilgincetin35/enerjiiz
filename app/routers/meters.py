from typing import Annotated

from fastapi import APIRouter, File, HTTPException, Query, UploadFile, status

from app.core.deps import AdminUser, CurrentUser, DbSession
from app.core.docs import AUTH_RESPONSES
from app.models.invoice import Invoice
from app.models.meter import Meter
from app.schemas.meter import BulkMeterUploadResponse, MeterCreate, MeterRead, MeterUpdate
from app.services import building_service, meter_service

router = APIRouter(prefix="/meters", tags=["Sayaçlar"], responses=AUTH_RESPONSES)


def _get_or_404(db, meter_id: int) -> Meter:
    meter = meter_service.get_meter_by_id(db, meter_id)
    if not meter:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Sayaç bulunamadı.")
    return meter


def _check(db, building_id: int, subscriber_no: str, resource_type, current_id: int | None = None) -> None:
    """Bina var mı ve abone numarası + kaynak türü benzersiz mi?"""
    if not building_service.get_building_by_id(db, building_id):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Seçilen bina bulunamadı.")
    other = meter_service.get_meter_by_subscriber_and_resource(db, subscriber_no, resource_type)
    if other and other.meter_id != current_id:
        raise HTTPException(status.HTTP_409_CONFLICT, "Bu abone numarası ve kaynak türüyle kayıtlı bir sayaç var.")


@router.get("", response_model=list[MeterRead], summary="Sayaçları listele")
def list_meters(
    db: DbSession,
    _: CurrentUser,
    building_id: Annotated[int | None, Query(gt=0)] = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
):
    return meter_service.list_meters(db, building_id=building_id, skip=skip, limit=limit)


@router.post("", response_model=MeterRead, status_code=status.HTTP_201_CREATED, summary="Sayaç ekle")
def create_meter(data: MeterCreate, db: DbSession, _: AdminUser):
    _check(db, data.building_id, data.subscriber_no, data.resource_type)
    return meter_service.create_meter(db, data)


@router.post(
    "/bulk-upload",
    response_model=BulkMeterUploadResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Excel ile toplu sayaç ekle",
)
def bulk_upload_meters(db: DbSession, _: AdminUser, file: Annotated[UploadFile, File()]):
    """Zorunlu sütunlar: `building_id`, `subscriber_no`, `resource_type`."""
    if not (file.filename or "").lower().endswith(".xlsx"):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Yalnızca .xlsx dosyası yükleyebilirsiniz.")
    try:
        return meter_service.bulk_create_meters_from_excel(db, file.file.read())
    except ValueError as exc:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(exc)) from exc


@router.get("/{meter_id}", response_model=MeterRead, summary="Sayaç ayrıntısı")
def get_meter(meter_id: int, db: DbSession, _: CurrentUser):
    return _get_or_404(db, meter_id)


@router.put("/{meter_id}", response_model=MeterRead, summary="Sayacı güncelle")
def update_meter(meter_id: int, data: MeterUpdate, db: DbSession, _: AdminUser):
    """Yalnızca gönderilen alanlar değişir."""
    meter = _get_or_404(db, meter_id)
    _check(
        db,
        data.building_id or meter.building_id,
        data.subscriber_no or meter.subscriber_no,
        data.resource_type or meter.resource_type,
        current_id=meter_id,
    )
    return meter_service.update_meter(db, meter, data)


@router.delete("/{meter_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Sayacı sil")
def delete_meter(meter_id: int, db: DbSession, _: AdminUser):
    """Faturası olan sayaç silinemez."""
    meter = _get_or_404(db, meter_id)
    if db.query(Invoice.invoice_id).filter(Invoice.meter_id == meter_id).first():
        raise HTTPException(status.HTTP_409_CONFLICT, "Bu sayaca bağlı faturalar olduğu için silinemez.")
    meter_service.delete_meter(db, meter)
