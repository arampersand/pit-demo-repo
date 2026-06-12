"""Tests for the task API — some intentionally failing."""

import pytest
from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_list_empty(client):
    r = client.get("/tasks")
    assert r.status_code == 200
    assert r.get_json() == []


def test_create_task(client):
    r = client.post("/tasks", json={"title": "Buy milk"})
    assert r.status_code == 201
    data = r.get_json()
    assert data["title"] == "Buy milk"
    assert data["done"] is False


def test_create_task_no_title(client):
    """This test exposes the missing validation bug."""
    r = client.post("/tasks", json={})
    # BUG: this will return 500 instead of 400
    assert r.status_code == 400


def test_update_nonexistent(client):
    """This test exposes the bounds-check bug."""
    r = client.put("/tasks/999", json={"done": True})
    # BUG: returns 500 instead of 404
    assert r.status_code == 404
