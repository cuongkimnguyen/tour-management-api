from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user():
    response = client.post("/auth/register", json={"email": "test@example.com", "password": "password123", "org_id": 1})
    assert response.status_code == 201
    assert "access" in response.json()
    assert "refresh" in response.json()

def test_login_user():
    response = client.post("/auth/login", json={"email": "test@example.com", "password": "password123"})
    assert response.status_code == 200
    assert "access" in response.json()
    assert "refresh" in response.json()

def test_refresh_token():
    login_response = client.post("/auth/login", json={"email": "test@example.com", "password": "password123"})
    refresh_token = login_response.json()["refresh"]
    response = client.post("/auth/refresh", json={"token": refresh_token})
    assert response.status_code == 200
    assert "access" in response.json()

def test_get_current_user():
    login_response = client.post("/auth/login", json={"email": "test@example.com", "password": "password123"})
    access_token = login_response.json()["access"]
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {access_token}"})
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"