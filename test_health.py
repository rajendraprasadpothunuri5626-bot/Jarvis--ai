from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_status_is_explicit_about_unconfigured_integrations():
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    assert response.json()["voice_provider"] == "not_configured"
