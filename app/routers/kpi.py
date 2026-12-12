from typing import Annotated

from fastapi import APIRouter, Query

from app.core.deps import CurrentUser, DbSession
from app.core.docs import AUTH_RESPONSES
from app.schemas.kpi import (
    BuildingKpiItem,
    BuildingPeriodKpiItem,
    KpiOverviewResponse,
    PeriodKpiItem,
    ResourceKpiItem,
)
from app.services import kpi_service

router = APIRouter(prefix="/kpi", tags=["Göstergeler"], responses=AUTH_RESPONSES)

Period = Annotated[str | None, Query(description="Boş bırakılırsa tüm dönemler (YYYY-MM)")]


@router.get("/overview", response_model=KpiOverviewResponse, summary="Genel toplamlar")
def overview(db: DbSession, _: CurrentUser, billing_period: Period = None):
    return kpi_service.get_kpi_overview(db, billing_period)


@router.get("/by-building", response_model=list[BuildingKpiItem], summary="Bina bazında")
def by_building(db: DbSession, _: CurrentUser, billing_period: Period = None):
    return kpi_service.get_kpis_by_building(db, billing_period)


@router.get("/by-resource", response_model=list[ResourceKpiItem], summary="Kaynak bazında")
def by_resource(db: DbSession, _: CurrentUser, billing_period: Period = None):
    return kpi_service.get_kpis_by_resource(db, billing_period)


@router.get("/by-period", response_model=list[PeriodKpiItem], summary="Dönem bazında")
def by_period(db: DbSession, _: CurrentUser):
    return kpi_service.get_kpis_by_period(db)


@router.get("/by-building-period", response_model=list[BuildingPeriodKpiItem], summary="Bina ve dönem bazında")
def by_building_period(db: DbSession, _: CurrentUser):
    return kpi_service.get_kpis_by_building_period(db)
