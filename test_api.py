from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_is_online():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

def test_status_reports_configuration_without_secrets():
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    body = response.json()
    assert "ai_provider_configured" in body
    assert "database_configured" in body

def test_chat_rejects_empty_message():
    response = client.post("/api/v1/chat", json={"message": ""})
    assert response.status_code == 422
