"""Uygulama ayarları. Değerler .env dosyasından okunur (AGENTS.md > Güvenlik)."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    database_url: str | None = None  # boşsa SQLite (enerji.db) kullanılır
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    demo_mode: bool = False


settings = Settings()
