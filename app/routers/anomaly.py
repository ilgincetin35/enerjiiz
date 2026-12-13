from enum import StrEnum

from fastapi import APIRouter, HTTPException, status

from app.core.deps import CurrentUser, DbSession, EngineerUser, StaffUser
from app.core.docs import AUTH_RESPONSES
from app.models.user import UserRole
from app.schemas.anomaly import AnomalyCloseRequest, AnomalyDetail, AnomalyResponse
from app.services import anomaly_service

router = APIRouter(prefix="/anomalies", tags=["Anomaliler"], responses=AUTH_RESPONSES)

NOT_FOUND = HTTPException(status.HTTP_404_NOT_FOUND, "Anomali kaydı bulunamadı.")


class AnomalyStatus(StrEnum):
    OPEN = "OPEN"
    CLOSED = "CLOSED"


class Severity(StrEnum):
    WARNING = "WARNING"
    CRITICAL = "CRITICAL"


@router.get("", response_model=list[AnomalyResponse], summary="Anomalileri listele")
def list_anomalies(
    db: DbSession,
    current_user: CurrentUser,
    status: AnomalyStatus | None = None,
    severity: Severity | None = None,
):
    """`EXECUTIVE` rolü özet görür: müdahale notu ve kapatan kişi gönderilmez."""
    anomalies = anomaly_service.list_anomalies(db, status=status)
    if severity:
        anomalies = [a for a in anomalies if a.severity == severity]
    if current_user.role == UserRole.EXECUTIVE:
        hidden = {"intervention_note": None, "closed_by": None}
        anomalies = [a.model_copy(update=hidden) for a in anomalies]
    return anomalies


@router.get("/{anomaly_id}", response_model=AnomalyDetail, summary="Anomali ayrıntısı ve tüketim geçmişi")
def get_anomaly(anomaly_id: int, db: DbSession, _: StaffUser):
    try:
        return anomaly_service.get_anomaly_detail(db, anomaly_id)
    except anomaly_service.AnomalyNotFound as exc:
        raise NOT_FOUND from exc


@router.patch("/{anomaly_id}/resolve", response_model=AnomalyResponse, summary="Müdahale notuyla kapat")
def resolve_anomaly(anomaly_id: int, payload: AnomalyCloseRequest, db: DbSession, current_user: EngineerUser):
    """Yalnızca `ENGINEER`. Tasarruf tutarı boş bırakılırsa sistemin önerisi kaydedilir."""
    try:
        return anomaly_service.close_anomaly(db, anomaly_id, payload, current_user.user_id)
    except anomaly_service.AnomalyNotFound as exc:
        raise NOT_FOUND from exc
    except anomaly_service.AnomalyAlreadyClosed as exc:
        raise HTTPException(status.HTTP_409_CONFLICT, "Bu anomali daha önce kapatılmış.") from exc
