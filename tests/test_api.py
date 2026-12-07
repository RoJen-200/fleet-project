from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_trip_negative_km():
    response = client.post(
        "/trips",
        json={"vehicle": "KAMAZ-01", "km": -5, "trip_date": "2026-11-05"},
    )
    assert response.status_code == 422


def test_create_trip_bad_date():
    response = client.post(
        "/trips",
        json={"vehicle": "KAMAZ-01", "km": 5, "trip_date": "вчера"},
    )
    assert response.status_code == 422


def test_create_trip_missing_vehicle():
    response = client.post(
        "/trips",
        json={"km": 5, "trip_date": "2026-11-05"},
    )
    assert response.status_code == 422