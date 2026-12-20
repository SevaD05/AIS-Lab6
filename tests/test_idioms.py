from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Idiomix Dictionary API"


def test_get_all_phrases():
    response = client.get("/phrases/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 31


def test_get_phrase_by_id():
    response = client.get("/phrases/31")

    assert response.status_code == 200
    assert response.json()["id"] == 31


def test_get_nonexistent_phrase():
    response = client.get("/phrases/9999")

    assert response.status_code == 404


def test_search_english():
    response = client.get("/phrases/search", params={"q": "cat"})

    assert response.status_code == 200
    assert len(response.json()) > 0


def test_search_russian():
    response = client.get("/phrases/search/ru", params={"q": "умереть"})

    assert response.status_code == 200
    assert len(response.json()) > 0