from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

def test_ask():
    response = client.post("/ask", json={"question": "hello"})
    assert response.status_code == 200
    assert response.json()["your question"] == "hello"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_ask_wrong_field():
    response = client.post("/ask", json={})
    assert response.status_code == 422