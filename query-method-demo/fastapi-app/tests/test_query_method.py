from fastapi.testclient import TestClient

from app.main import app


def test_query_method():
    client = TestClient(app)
    response = client.request("QUERY", "/query", data='{"q":"fastapi"}')
    assert response.status_code == 200
    assert response.json()["method"] == "QUERY"
