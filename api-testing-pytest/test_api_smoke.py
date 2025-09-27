import pytest
import requests

@pytest.fixture(scope="session")
def base_url():
    return "https://jsonplaceholder.typicode.com"

def test_get_post_1(base_url):
    r = requests.get(f"{base_url}/posts/1", timeout=10)
    assert r.status_code == 200
    body = r.json()
    for k in ("userId", "id", "title", "body"):
        assert k in body

def test_create_post(base_url):
    payload = {"title": "smoke", "body": "demo", "userId": 1}
    r = requests.post(f"{base_url}/posts", json=payload, timeout=10)
    # Service echoes with a 201-style create in most clients; accept 200/201 to be robust
    assert r.status_code in (200, 201)
    res = r.json()
    assert res["title"] == payload["title"]
    assert "id" in res
