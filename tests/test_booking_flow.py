from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_booking():
    response = client.post("/bookings", json={
        "tour_id": 1,
        "departure_id": 1,
        "pax_adult": 2,
        "pax_child": 1,
        "promo_code": "SUMMER21"
    })
    assert response.status_code == 201
    assert "id" in response.json()

def test_hold_seats():
    response = client.post("/bookings/1/hold")
    assert response.status_code == 200
    assert response.json()["status"] == "held"

def test_confirm_payment():
    response = client.post("/bookings/1/payments/confirm", json={
        "amount": 100,
        "currency": "USD",
        "provider": "stripe",
        "tx_ref": "txn_12345"
    })
    assert response.status_code == 200
    assert response.json()["status"] == "confirmed"