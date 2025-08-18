from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_list_availability():
    response = client.get("/tours/{id}/availability?from=2023-01-01&to=2023-01-31")
    assert response.status_code == 200
    assert "availability" in response.json()

def test_availability_no_tour():
    response = client.get("/tours/999/availability?from=2023-01-01&to=2023-01-31")
    assert response.status_code == 404
    assert response.json() == {"detail": "Tour not found"}

def test_availability_invalid_dates():
    response = client.get("/tours/{id}/availability?from=invalid-date&to=2023-01-31")
    assert response.status_code == 422
    assert "detail" in response.json()