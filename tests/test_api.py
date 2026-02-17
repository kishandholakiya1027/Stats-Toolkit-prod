from fastapi.testclient import TestClient
import pytest
from app.api import app

client = TestClient(app)

def test_api_mode_single():
    response = client.post("/api/mode", json={"data": [1, 2, 2, 3]})
    assert response.status_code == 200
    assert response.json() == {"modes": [2], "count": 1}

def test_api_mode_multiple():
    response = client.post("/api/mode", json={"data": ["a", "a", "b", "b"]})
    assert response.status_code == 200
    assert sorted(response.json()["modes"]) == ["a", "b"]
    assert response.json()["count"] == 2

def test_api_mode_invalid_input():
    response = client.post("/api/mode", json={"data": []})
    assert response.status_code == 400
    assert "empty dataset" in response.json()["detail"]

def test_api_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
