from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy.exc import IntegrityError

from app.core.deps import AdminUser, CurrentUser, DbSession
from app.core.docs import AUTH_RESPONSES
from app.models.building import Building
from app.schemas.building import BuildingCreate, BuildingRead, BuildingUpdate
from app.schemas.meter import MeterRead
from app.services import building_service, meter_service

router = APIRouter(prefix="/buildings", tags=["Binalar"], responses=AUTH_RESPONSES)


def _get_or_404(db, building_id: int) -> Building:
    building = building_service.get_building_by_id(db, building_id)
    if not building:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Bina bulunamadı.")
    return building


@router.get("", response_model=list[BuildingRead], summary="Binaları listele")
def list_buildings(
    db: DbSession,
    _: CurrentUser,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
):
    return building_service.list_buildings(db, skip=skip, limit=limit)


@router.post("", response_model=BuildingRead, status_code=status.HTTP_201_CREATED, summary="Bina ekle")
def create_building(data: BuildingCreate, db: DbSession, _: AdminUser):
    return building_service.create_building(db, data)


@router.get("/{building_id}", response_model=BuildingRead, summary="Bina ayrıntısı")
def get_building(building_id: int, db: DbSession, _: CurrentUser):
    return _get_or_404(db, building_id)


@router.get("/{building_id}/meters", response_model=list[MeterRead], summary="Binanın sayaçları")
def get_building_meters(building_id: int, db: DbSession, _: CurrentUser):
    _get_or_404(db, building_id)
    return meter_service.list_meters(db, building_id=building_id, limit=500)


@router.put("/{building_id}", response_model=BuildingRead, summary="Binayı güncelle")
def update_building(building_id: int, data: BuildingUpdate, db: DbSession, _: AdminUser):
    """Yalnızca gönderilen alanlar değişir. Verimlilik puanları yeniden hesaplanır."""
    return building_service.update_building(db, _get_or_404(db, building_id), data)


@router.delete("/{building_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Binayı sil")
def delete_building(building_id: int, db: DbSession, _: AdminUser):
    """Sayacı olan bina silinemez."""
    building = _get_or_404(db, building_id)
    if meter_service.list_meters(db, building_id=building_id, limit=1):
        raise HTTPException(status.HTTP_409_CONFLICT, "Bu binaya bağlı sayaçlar olduğu için silinemez.")
    try:
        building_service.delete_building(db, building)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "Bu binaya bağlı kayıtlar olduğu için silinemez.") from exc
