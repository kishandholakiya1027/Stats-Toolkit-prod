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

def test_api_query():
    response = client.post("/api/query", json={"data": [1, 1, 2], "prompt": "What is the mode?"})
    assert response.status_code == 200
    assert "most frequent item is '1'" in response.json()["answer"]

def test_api_query_empty():
    response = client.post("/api/query", json={"data": [], "prompt": "mode?"})
    assert response.status_code == 200
    assert "dataset is empty" in response.json()["answer"]

def test_api_stats():
    response = client.post("/api/stats", json={"data": [1, 2, 3]})
    assert response.status_code == 200
    res = response.json()
    assert res["mean"] == 2.0
    assert res["median"] == 2.0
    assert res["size"] == 3
    # IQR for [1, 2, 3]: Q1=1.5, Q3=2.5, IQR=1.0
    assert res["iqr"] == 1.0
    assert res["min"] == 1.0
    assert res["max"] == 3.0
