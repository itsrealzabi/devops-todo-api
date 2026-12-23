import pytest
from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "DevOps Todo API" in res.get_json()["message"]


def test_health_check(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"


def test_get_todos(client):
    res = client.get("/todos")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)


def test_add_todo(client):
    res = client.post("/todos", json={"title": "Test CI Pipeline"})
    assert res.status_code == 201
    assert res.get_json()["title"] == "Test CI Pipeline"


def test_add_todo_missing_title(client):
    res = client.post("/todos", json={})
    assert res.status_code == 400
    assert "error" in res.get_json()
