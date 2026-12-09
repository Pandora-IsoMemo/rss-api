from fastapi.testclient import TestClient

import api.main as main


def test_startup_builds_connection_and_uses_rss_articles(monkeypatch, mongo_client):
    captured = {}

    def fake_mongo_client(connection_string):
        captured["uri"] = connection_string
        return mongo_client

    monkeypatch.setattr(main, "MongoClient", fake_mongo_client)

    with TestClient(main.app):
        assert captured["uri"] == "mongodb://user:pw@localhost:27017/?authSource=rss"
        assert main.db.name == "rss"
        assert main.collection.name == "articles"


def test_shutdown_closes_client(monkeypatch, mongo_client):
    closed = []
    mongo_client.close = lambda: closed.append(True)
    monkeypatch.setattr(main, "MongoClient", lambda *a, **k: mongo_client)

    with TestClient(main.app):
        pass

    assert closed == [True]


def test_shutdown_without_client_does_not_fail(monkeypatch):
    monkeypatch.setattr(main, "client", None)

    main.shutdown_db_client()
