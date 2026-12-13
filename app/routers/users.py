from fastapi import APIRouter, HTTPException, status

from app.core.deps import AdminUser, DbSession
from app.core.docs import AUTH_RESPONSES
from app.schemas.user import UserCreate, UserRead
from app.services import user_service

router = APIRouter(prefix="/users", tags=["Kullanıcılar"], responses=AUTH_RESPONSES)


@router.get("", response_model=list[UserRead], summary="Kullanıcıları listele")
def list_users(db: DbSession, _: AdminUser):
    return user_service.list_users(db)


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED, summary="Kullanıcı ekle")
def create_user(data: UserCreate, db: DbSession, _: AdminUser):
    if user_service.get_user_by_email(db, data.email):
        raise HTTPException(status.HTTP_409_CONFLICT, "Bu e-posta adresiyle kayıtlı bir kullanıcı var.")
    return user_service.create_user(db, data)
