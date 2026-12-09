import datetime

import pytest

import api.main as main


def test_returns_articles_after_date_with_string_id(client, articles):
    articles.insert_many(
        [
            {"title": "old", "ts_last_feed_updated": datetime.datetime(2024, 1, 1, 12)},
            {"title": "new", "ts_last_feed_updated": datetime.datetime(2024, 1, 3, 12)},
        ]
    )

    response = client.get("/articles/", params={"date": "2024-01-02"})

    assert response.status_code == 200
    body = response.json()
    assert [a["title"] for a in body] == ["new"]
    assert isinstance(body[0]["_id"], str)


def test_date_boundary_is_exclusive(client, articles):
    articles.insert_one({"title": "midnight", "ts_last_feed_updated": datetime.datetime(2024, 1, 2)})

    response = client.get("/articles/", params={"date": "2024-01-02"})

    assert response.json() == []


def test_empty_collection_returns_empty_list(client):
    response = client.get("/articles/", params={"date": "2024-01-02"})

    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.parametrize("params", [{}, {"date": "not-a-date"}, {"date": "2024-13-45"}])
def test_invalid_or_missing_date_returns_422(client, params):
    assert client.get("/articles/", params=params).status_code == 422


def test_database_error_returns_500(client, monkeypatch):
    class BrokenCollection:
        def find(self, *args, **kwargs):
            raise RuntimeError("db down")

    monkeypatch.setattr(main, "collection", BrokenCollection())

    response = client.get("/articles/", params={"date": "2024-01-02"})

    assert response.status_code == 500
    assert response.json()["detail"] == "db down"


def test_openapi_schema_is_served(client):
    assert "/articles/" in client.get("/openapi.json").json()["paths"]
