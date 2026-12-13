"""Tüm hataları tek biçimde ve Türkçe döndürür: {"detail": "..."}"""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

_DEFAULTS = {
    "Not Found": "Aradığınız adres bulunamadı.",
    "Method Not Allowed": "Bu adres bu işlem türünü desteklemiyor.",
}

_FIELDS = {
    "username": "E-posta",
    "password": "Parola",
    "email": "E-posta",
    "full_name": "Ad soyad",
    "role": "Rol",
    "building_name": "Bina adı",
    "building_type": "Kategori",
    "area_sqm": "Alan",
    "occupant_count": "Kişi sayısı",
    "building_id": "Bina",
    "meter_id": "Sayaç",
    "subscriber_no": "Abone numarası",
    "resource_type": "Kaynak türü",
    "billing_period": "Fatura dönemi",
    "consumption_amount": "Tüketim",
    "total_cost_tl": "Tutar",
    "intervention_note": "Müdahale notu",
    "saved_amount_tl": "Tasarruf tutarı",
    "file": "Dosya",
}


def translate_error(error: dict) -> str:
    """Pydantic hatasını kullanıcıya gösterilebilir Türkçe cümleye çevirir."""
    ctx = error.get("ctx") or {}
    name = str(error["loc"][-1]) if error.get("loc") else ""
    field = _FIELDS.get(name, name)
    kind = error["type"]
    if kind == "value_error" and name != "email":
        return f"{field}: {str(ctx.get('error', 'geçersiz değer')).rstrip('.')}."
    message = {
        "missing": "zorunludur",
        "string_too_short": f"en az {ctx.get('min_length')} karakter olmalıdır",
        "string_too_long": f"en fazla {ctx.get('max_length')} karakter olabilir",
        "greater_than": f"{ctx.get('gt')} değerinden büyük olmalıdır",
        "greater_than_equal": f"en az {ctx.get('ge')} olmalıdır",
        "less_than_equal": f"en fazla {ctx.get('le')} olabilir",
        "enum": "listedeki değerlerden biri olmalıdır",
    }.get(kind)
    if message is None:
        if "parsing" in kind or kind.endswith("_type"):
            message = "geçerli bir değer olmalıdır"
        else:
            message = "geçersiz"
    return f"{field} {message}."


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(StarletteHTTPException)
    async def http_error(_: Request, exc: StarletteHTTPException):
        return JSONResponse(
            {"detail": _DEFAULTS.get(exc.detail, exc.detail)}, status_code=exc.status_code, headers=exc.headers
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error(_: Request, exc: RequestValidationError):
        return JSONResponse({"detail": " ".join(translate_error(e) for e in exc.errors())}, status_code=422)
