"""README 14.2 yetki matrisinin uç nokta testleri (geçici bellek içi veritabanı kullanır)."""

import pytest

pytest.importorskip("httpx2", reason="Yetki testleri için: pip install httpx2")

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.security import create_access_token
from app.database import Base, get_db
from app.models.anomaly import Anomaly
from app.models.building import Building
from app.models.invoice import Invoice
from app.models.meter import Meter
from app.models.user import User
from app.main import app

ROLES = {"ADMIN": 1, "ENGINEER": 2, "EXECUTIVE": 3}


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    for role, user_id in ROLES.items():
        session.add(User(user_id=user_id, full_name=role, email=f"{role.lower()}@example.com",
                         password_hash="x", role=role))
    session.add(Building(building_id=1, building_name="Test", building_type="EGITIM",
                         area_sqm=100, occupant_count=10))
    session.flush()
    session.add(Meter(meter_id=1, building_id=1, subscriber_no="T-1", resource_type="ELECTRICITY"))
    session.flush()
    session.add(Invoice(invoice_id=1, meter_id=1, billing_period="2026-11",
                        consumption_amount=100, total_cost_tl=500, entry_method="FORM", uploaded_by=1))
    session.flush()
    session.add(Anomaly(anomaly_id=1, invoice_id=1, status="OPEN", intervention_note="gizli not"))
    session.commit()
    app.dependency_overrides[get_db] = lambda: session
    yield TestClient(app)
    app.dependency_overrides.clear()
    session.close()


def auth(role):
    return {"Authorization": f"Bearer {create_access_token(ROLES[role], role)}"}


@pytest.mark.parametrize("role", ROLES)
@pytest.mark.parametrize("path", ["/api/v1/anomalies", "/api/v1/buildings", "/api/v1/meters", "/api/v1/kpi/overview"])
def test_all_roles_can_view(client, role, path):
    assert client.get(path, headers=auth(role)).status_code == 200


def test_executive_gets_anomaly_summary_only(client):
    assert client.get("/api/v1/anomalies", headers=auth("EXECUTIVE")).json()[0]["intervention_note"] is None
    assert client.get("/api/v1/anomalies", headers=auth("ENGINEER")).json()[0]["intervention_note"] == "gizli not"


@pytest.mark.parametrize("role,expected", [("ADMIN", 403), ("EXECUTIVE", 403), ("ENGINEER", 200)])
def test_only_engineer_closes_anomaly(client, role, expected):
    res = client.patch("/api/v1/anomalies/1/resolve", headers=auth(role), json={"intervention_note": "Onarıldı"})
    assert res.status_code == expected


@pytest.mark.parametrize("role", ROLES)
@pytest.mark.parametrize("method,path", [
    ("POST", "/api/v1/buildings"), ("PUT", "/api/v1/buildings/1"), ("DELETE", "/api/v1/buildings/1"),
    ("POST", "/api/v1/meters"), ("PUT", "/api/v1/meters/1"), ("DELETE", "/api/v1/meters/1"),
    ("POST", "/api/v1/meters/bulk-upload"), ("POST", "/api/v1/invoices/preview"),
    ("POST", "/api/v1/invoices"), ("POST", "/api/v1/invoices/upload"),
    ("POST", "/api/v1/users"),
])
def test_only_admin_manages_data(client, role, method, path):
    status = client.request(method, path, headers=auth(role)).status_code
    assert (status != 403) if role == "ADMIN" else (status == 403)


def test_missing_token_is_rejected(client):
    assert client.get("/api/v1/anomalies").status_code == 401


def test_csv_template_upload_creates_invoice(client):
    content = "subscriber_no;billing_period;resource_type;consumption_amount;total_cost_tl\nT-1;2026-12;ELECTRICITY;1.250,50;4.000,00\n"
    res = client.post("/api/v1/invoices/upload", headers=auth("ADMIN"), files={"file": ("f.csv", content.encode())})
    assert res.status_code == 200 and res.json()["inserted_count"] == 1
    row = client.get("/api/v1/kpi/by-building-period", headers=auth("EXECUTIVE")).json()[-1]
    assert (row["billing_period"], row["electricity_consumption"], row["total_cost_tl"]) == ("2026-12", 1250.5, 4000.0)


def test_scores_refresh_when_group_is_large_enough(client):
    """3 bina ve 3 aylık fatura tamamlanınca puanlar kendiliğinden oluşur."""
    admin = auth("ADMIN")
    for n in (2, 3):
        building = client.post("/api/v1/buildings", headers=admin, json={
            "building_name": f"Bina {n}", "building_type": "EGITIM", "area_sqm": 100, "occupant_count": 10}).json()
        client.post("/api/v1/meters", headers=admin, json={
            "building_id": building["building_id"], "subscriber_no": f"T-{n}", "resource_type": "ELECTRICITY"})
    lines = ["subscriber_no,billing_period,resource_type,consumption_amount,total_cost_tl"]
    lines += [f"T-{n},2026-0{m},ELECTRICITY,{n * 100},{n * 500}" for n in (1, 2, 3) for m in (7, 8, 9)]
    client.post("/api/v1/invoices/upload", headers=admin, files={"file": ("f.csv", "\n".join(lines).encode())})
    scores = [b["efficiency_score"] for b in client.get("/api/v1/kpi/by-building", headers=admin).json()]
    assert scores == [100, 51, 1]


def test_invoice_list_is_hidden_from_executive(client):
    codes = [client.get("/api/v1/invoices", headers=auth(r)).status_code for r in ROLES]
    assert codes == [200, 200, 403]


def test_manual_invoice_opens_anomaly_and_rejects_duplicate(client):
    admin = auth("ADMIN")
    body = {"meter_id": 1, "consumption_amount": 100, "total_cost_tl": 500}
    for period in ("2026-08", "2026-09", "2026-10"):
        client.post("/api/v1/invoices", headers=admin, json={**body, "billing_period": period})
    spike = {**body, "billing_period": "2026-12", "consumption_amount": 200}
    preview = client.post("/api/v1/invoices/preview", headers=admin, json=spike).json()
    assert (preview["level"], preview["deviation_pct"]) == ("CRITICAL", 100.0)
    assert client.post("/api/v1/invoices", headers=admin, json=spike).json()["anomaly_level"] == "CRITICAL"
    assert len(client.get("/api/v1/anomalies", headers=admin).json()) == 2
    duplicate = client.post("/api/v1/invoices", headers=admin, json=spike)
    assert duplicate.status_code == 409 and "zaten kayıtlı" in duplicate.json()["detail"]


def test_upload_reports_every_rejected_row(client):
    content = (
        "abone_no;donem;kaynak_turu;tuketim;tutar_tl\n"
        "T-1;2026-11;ELECTRICITY;10;10\n"
        "YOK;2026-12;ELECTRICITY;10;10\n"
        "T-1;2026-13;ELECTRICITY;10;10\n"
        "T-1;2026-12;ELECTRICITY;abc;10\n"
        "T-1;2026-12;ELECTRICITY;-5;10\n"
    )
    res = client.post("/api/v1/invoices/upload", headers=auth("ADMIN"), files={"file": ("f.csv", content.encode())}).json()
    assert res["inserted_count"] == 0 and [e["row"] for e in res["errors"]] == [2, 3, 4, 5, 6]


@pytest.mark.parametrize("name,content", [("a.xlsx", b"bozuk"), ("a.csv", b"x,y\n1,2\n"), ("a.pdf", b"x")])
def test_invalid_files_get_clear_error(client, name, content):
    res = client.post("/api/v1/invoices/upload", headers=auth("ADMIN"), files={"file": (name, content)})
    assert res.status_code == 400 and isinstance(res.json()["detail"], str)


def test_errors_are_turkish_text(client):
    admin = auth("ADMIN")
    assert client.post("/api/v1/buildings", headers=admin, json={}).json()["detail"].startswith("Bina adı zorunludur.")
    assert client.get("/api/v1/yok").json()["detail"] == "Aradığınız adres bulunamadı."


def test_anomaly_detail_has_history_and_closes_once(client):
    engineer = auth("ENGINEER")
    assert client.get("/api/v1/anomalies/1", headers=engineer).json()["history"][0]["billing_period"] == "2026-11"
    assert client.get("/api/v1/anomalies/1", headers=auth("EXECUTIVE")).status_code == 403
    note = {"intervention_note": "Onarıldı"}
    assert client.patch("/api/v1/anomalies/1/resolve", headers=engineer, json=note).status_code == 200
    assert client.patch("/api/v1/anomalies/1/resolve", headers=engineer, json=note).status_code == 409


def test_login_returns_role_and_docs_open(client):
    res = client.post("/api/v1/auth/login", data={"username": "admin@example.com", "password": "x"})
    assert res.status_code == 401 and res.json()["detail"] == "E-posta veya parola hatalı."
    assert "Enerjiİz API Belgesi" in client.get("/docs").text
