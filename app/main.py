"""Enerjiİz API başlangıç noktası: uvicorn app.main:app --reload

Arayüz de aynı sunucudan sunulur: http://127.0.0.1:8000
"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import app.models  # noqa: F401  (tabloların tanınması için)
from app.core.docs import DESCRIPTION, TAGS, register_docs
from app.core.errors import register_error_handlers
from app.database import Base, engine
from app.routers import anomaly, auth, buildings, invoices, kpi, meters, users

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
API_PREFIX = "/api/v1"

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Enerjiİz API",
    version="1.1.0",
    summary="Kamu binaları için enerji kıyaslama ve fatura anomali servisi",
    description=DESCRIPTION,
    openapi_tags=TAGS,
    docs_url=None,
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:5500", "http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_error_handlers(app)
register_docs(app)

for module in (auth, users, buildings, meters, invoices, anomaly, kpi):
    app.include_router(module.router, prefix=API_PREFIX)


@app.get("/health", include_in_schema=False)
def health():
    return {"status": "ok", "version": app.version}


# En sonda kalmalı: yukarıdaki adreslerle eşleşmeyen istekler arayüz dosyalarına gider.

class FrontendFiles(StaticFiles):
    """Arayüz dosyaları güncellenince tarayıcının eski kopyayı kullanmasını önler."""

    def file_response(self, *args, **kwargs):
        response = super().file_response(*args, **kwargs)
        response.headers["Cache-Control"] = "no-cache"
        return response


app.mount("/", FrontendFiles(directory=FRONTEND_DIR, html=True), name="frontend")
