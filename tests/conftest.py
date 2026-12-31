import pytest
from fastapi.testclient import TestClient

from src.app import app


@pytest.fixture
def activity_data(monkeypatch):
    data = {
        "Chess Club": {
            "description": "Play chess",
            "schedule": "Fridays",
            "max_participants": 12,
            "participants": ["existing@example.com"],
        },
        "Art Club": {
            "description": "Make art",
            "schedule": "Mondays",
            "max_participants": 10,
            "participants": [],
        },
    }
    monkeypatch.setattr("src.app.activities", data)
    return data


@pytest.fixture
def client(activity_data):
    with TestClient(app) as test_client:
        yield test_client
