from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.core.config import settings
from app.core.deps import CurrentUser, DbSession
from app.core.security import create_access_token
from app.schemas.auth import Token
from app.schemas.user import UserRead
from app.services import user_service

router = APIRouter(prefix="/auth", tags=["Kimlik doğrulama"])


@router.post("/login", response_model=Token, summary="Giriş yap")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: DbSession):
    """E-posta (`username` alanı) ve parola ile giriş yapar, erişim belirteci döndürür."""
    user = user_service.authenticate_user(db, form.username.strip(), form.password)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-posta veya parola hatalı.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return Token(
        access_token=create_access_token(user.user_id, user.role), role=user.role, full_name=user.full_name
    )


@router.get("/me", response_model=UserRead, summary="Oturumdaki kullanıcı")
def read_me(current_user: CurrentUser):
    return current_user


@router.get("/demo-config", include_in_schema=False)
def demo_config():
    return {"demo_mode": settings.demo_mode}
