from typing import Annotated

from fastapi import APIRouter, File, HTTPException, Query, UploadFile, status

from app.core.deps import AdminUser, DbSession, StaffUser
from app.core.docs import AUTH_RESPONSES
from app.models.meter import ResourceType
from app.schemas.invoice import (
    InvoiceCreate,
    InvoiceCreated,
    InvoicePage,
    InvoicePreview,
    InvoicePreviewRequest,
    UploadSummary,
)
from app.services import invoice_service, upload_service

router = APIRouter(prefix="/invoices", tags=["Faturalar"], responses=AUTH_RESPONSES)

MAX_FILE_SIZE = 5 * 1024 * 1024
METER_NOT_FOUND = HTTPException(status.HTTP_404_NOT_FOUND, "Seçilen sayaç bulunamadı.")


@router.get("", response_model=InvoicePage, summary="Faturaları listele")
def list_invoices(
    db: DbSession,
    _: StaffUser,
    building_id: int | None = None,
    meter_id: int | None = None,
    resource_type: ResourceType | None = None,
    billing_period: Annotated[str | None, Query(description="YYYY-MM")] = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=200)] = 50,
):
    resource = resource_type.value if resource_type else None
    return invoice_service.list_invoices(db, building_id, meter_id, resource, billing_period, skip, limit)


@router.post("", response_model=InvoiceCreated, status_code=status.HTTP_201_CREATED, summary="Fatura ekle")
def create_invoice(data: InvoiceCreate, db: DbSession, current_user: AdminUser):
    """Faturayı kaydeder, sayacın geçmişiyle kıyaslar ve gerekirse anomali kaydı açar."""
    try:
        return invoice_service.create_manual_invoice(db, data, current_user.user_id)
    except invoice_service.MeterNotFound as exc:
        raise METER_NOT_FOUND from exc
    except invoice_service.DuplicateInvoice as exc:
        raise HTTPException(
            status.HTTP_409_CONFLICT, f"Bu sayacın {data.billing_period} dönemine ait faturası zaten kayıtlı."
        ) from exc


@router.post("/preview", response_model=InvoicePreview, summary="Kaydetmeden analiz et")
def preview_invoice(data: InvoicePreviewRequest, db: DbSession, _: AdminUser):
    """Girilen tüketimin anomali sayılıp sayılmayacağını gösterir; kayıt oluşturmaz."""
    try:
        return invoice_service.preview_invoice(db, data)
    except invoice_service.MeterNotFound as exc:
        raise METER_NOT_FOUND from exc


@router.post("/upload", response_model=UploadSummary, summary="Excel veya CSV ile toplu yükle")
def upload_invoices(db: DbSession, current_user: AdminUser, file: Annotated[UploadFile, File()]):
    """Zorunlu sütunlar: `subscriber_no`, `billing_period`, `resource_type`, `consumption_amount`,
    `total_cost_tl`. Hatalı satırlar nedeniyle birlikte raporlanır, geçerli satırlar kaydedilir."""
    filename = (file.filename or "").lower()
    if not filename.endswith((".xlsx", ".csv")):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Yalnızca .xlsx veya .csv dosyası yükleyebilirsiniz.")
    content = file.file.read(MAX_FILE_SIZE + 1)
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Dosya 5 MB'tan büyük olamaz.")
    try:
        return upload_service.import_invoices(db, content, filename.endswith(".csv"), current_user.user_id)
    except ValueError as exc:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(exc)) from exc
