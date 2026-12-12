"""Veritabanı bağlantısı.

Bağlantı adresi `.env` dosyasındaki `DATABASE_URL` değerinden okunur:
- `DATABASE_URL` yoksa proje kökündeki SQLite dosyası (`enerji.db`) kullanılır; demo kurulumsuz çalışır.
- MS SQL Server için örnek: `mssql+pyodbc://...` (bkz. `.env.example`).
- Verilen adrese bağlanılamazsa konsola uyarı yazılır ve yine `enerji.db` kullanılır.
"""

import logging
from pathlib import Path

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine, make_url
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings

logger = logging.getLogger("enerjiiz.database")

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "enerji.db"
DEFAULT_URL = f"sqlite:///{DB_PATH}"


def _normalize(url: str) -> str:
    """`sqlite:///enerji.db` gibi göreli SQLite yollarını proje köküne göre çözer."""
    parsed = make_url(url)
    db = parsed.database
    if parsed.get_backend_name() == "sqlite" and db and db != ":memory:" and not Path(db).is_absolute():
        return parsed.set(database=str(ROOT_DIR / db)).render_as_string(hide_password=False)
    return url


def _build_engine(url: str) -> Engine:
    if make_url(url).get_backend_name() == "sqlite":
        return create_engine(url, connect_args={"check_same_thread": False})
    return create_engine(url, pool_pre_ping=True)


def _create_engine() -> Engine:
    url = (settings.database_url or "").strip()
    if not url:
        return _build_engine(DEFAULT_URL)
    try:
        engine = _build_engine(_normalize(url))
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return engine
    except Exception as exc:  # sürücü yok, sunucu kapalı, hatalı adres vb.
        logger.warning("DATABASE_URL ile bağlanılamadı (%s). Yerel SQLite (enerji.db) kullanılıyor.",
                       exc.__class__.__name__)
        return _build_engine(DEFAULT_URL)


engine = _create_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
