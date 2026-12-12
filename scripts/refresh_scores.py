"""Tüm binaların verimlilik puanlarını yeniden hesaplar.

Proje ana klasöründe çalıştırın:
    python3 -m scripts.refresh_scores
"""

import app.models  # noqa: F401  (ilişkili modellerin yüklenmesi için)
import app.models.user  # noqa: F401
from app.database import SessionLocal
from app.services.benchmark_service import refresh_efficiency_scores

if __name__ == "__main__":
    with SessionLocal() as db:
        print(f"{refresh_efficiency_scores(db)} bina puanlandı.")
