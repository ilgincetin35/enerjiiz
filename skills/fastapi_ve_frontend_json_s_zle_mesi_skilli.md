# Skill: FastAPI ve Frontend JSON Sözleşmesi

**Sorumlu:** Yağmur, Kardelen, Kübra

Yağmur'un yazdığı FastAPI uçları ile Kardelen'in yazdığı arayüz bu adreslere, yetkilere ve JSON alanlarına birebir uymalıdır.

## 1. Genel Kurallar
* **Base Prefix:** `/api/v1`
* **Kimlik Doğrulama Başlığı:** `Authorization: Bearer <token>`
* **CORS:** FastAPI içinde `CORSMiddleware` açık tutulur.
* **Hata Yanıtı:** Tüm hatalar FastAPI `HTTPException` ile Türkçe `detail` alanında döner:
  ```json
  { "detail": "Bu tesisat numarasına kayıtlı bina bulunamadı." }
  ```

## 2. Standart Endpoint Listesi

Uç noktaların tam listesi README 25. bölümde, alanların güncel tanımı `/docs` sayfasındadır. Arayüzün en çok kullandığı sözleşmeler:

* `POST /api/v1/auth/login` (Herkes, form verisi): `username`, `password`
  * Yanıt: `{ "access_token", "token_type", "role", "full_name" }`
* `GET /api/v1/invoices` (`ADMIN`, `ENGINEER`)
  * Yanıt: `{ "total": 675, "items": [...] }`
* `POST /api/v1/invoices` (`ADMIN`)
  * İstek: `{ "meter_id": 1, "billing_period": "2026-12", "consumption_amount": 1050.0, "total_cost_tl": 43000.0 }`
  * Yanıtta kayıtla birlikte `anomaly_level` döner.
* `POST /api/v1/invoices/preview` (`ADMIN`): Kaydetmeden `level`, `average_consumption`, `deviation_pct`, `z_score`, `compared_periods` döner.
* `POST /api/v1/invoices/upload` (`ADMIN`, `multipart/form-data`, `.xlsx` veya `.csv`)
  * Yanıt: `{ "total_rows", "inserted_count", "skipped_count", "anomalies_detected", "errors": [{ "row", "reason" }] }`
* `GET /api/v1/anomalies` (Tüm roller): `?status=OPEN|CLOSED` ve `?severity=WARNING|CRITICAL` filtreleri. `EXECUTIVE` müdahale notunu görmez.
* `PATCH /api/v1/anomalies/{anomaly_id}/resolve` (`ENGINEER`)
  * İstek: `{ "intervention_note": "...", "saved_amount_tl": 26500.0 }` (`saved_amount_tl` isteğe bağlı)
* `GET /api/v1/kpi/overview`, `/by-building`, `/by-resource`, `/by-period`, `/by-building-period` (Tüm roller)
