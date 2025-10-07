from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_healthz():
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_items_crud():
    r = client.post("/items/abc", json={"name": "Widget", "description": "Test"})
    assert r.status_code == 200
    r2 = client.get("/items/abc")
    assert r2.status_code == 200
    assert r2.json()["name"] == "Widget"
