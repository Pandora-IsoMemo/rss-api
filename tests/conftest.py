import mongomock
import pytest
from fastapi.testclient import TestClient

import api.main as main


@pytest.fixture
def mongo_client(monkeypatch):
    for key, value in {
        "DB_USER": "user",
        "DB_PASSWORD": "pw",
        "DB_HOST": "localhost",
        "DB_PORT": "27017",
    }.items():
        monkeypatch.setenv(key, value)
    return mongomock.MongoClient()


@pytest.fixture
def client(monkeypatch, mongo_client):
    monkeypatch.setattr(main, "MongoClient", lambda *args, **kwargs: mongo_client)
    with TestClient(main.app) as test_client:
        yield test_client


@pytest.fixture
def articles(client):
    return main.collection
