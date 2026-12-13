from sqlalchemy.orm import Session

from app.models.building import Building
from app.schemas.building import BuildingCreate, BuildingUpdate
from app.services.benchmark_service import refresh_efficiency_scores


def create_building(db: Session, data: BuildingCreate) -> Building:
    building = Building(**data.model_dump())
    db.add(building)
    db.commit()
    db.refresh(building)
    return building


def list_buildings(db: Session, skip: int = 0, limit: int = 100) -> list[Building]:
    return (
        db.query(Building)
        .order_by(Building.building_id.asc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_building_by_id(db: Session, building_id: int) -> Building | None:
    return db.query(Building).filter(Building.building_id == building_id).first()


def update_building(db: Session, building: Building, data: BuildingUpdate) -> Building:
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(building, key, value)
    db.commit()
    refresh_efficiency_scores(db)
    db.refresh(building)
    return building


def delete_building(db: Session, building: Building) -> None:
    db.delete(building)
    db.commit()
    refresh_efficiency_scores(db)