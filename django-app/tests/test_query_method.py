from django.test import Client


def test_query_method():
    client = Client()
    response = client.generic("QUERY", "/query/", data='{"q":"django"}', content_type="application/json")
    assert response.status_code == 200
    assert response.json()["method"] == "QUERY"
