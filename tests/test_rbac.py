from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_admin_access():
    response = client.get("/some_admin_route", headers={"Authorization": "Bearer admin_token"})
    assert response.status_code == 200

def test_sales_lead_access():
    response = client.get("/some_sales_route", headers={"Authorization": "Bearer sales_lead_token"})
    assert response.status_code == 200

def test_unauthorized_access():
    response = client.get("/some_protected_route", headers={"Authorization": "Bearer user_token"})
    assert response.status_code == 403

def test_admin_bypass():
    response = client.get("/some_protected_route", headers={"Authorization": "Bearer admin_token"})
    assert response.status_code == 200

def test_role_permissions():
    response = client.get("/some_role_specific_route", headers={"Authorization": "Bearer role_specific_token"})
    assert response.status_code == 200

def test_invalid_token():
    response = client.get("/some_protected_route", headers={"Authorization": "Bearer invalid_token"})
    assert response.status_code == 401