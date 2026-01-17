import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.cache import LRUCache
from app.config import settings
from app.db import Base
from app.main import app, get_db

engine = create_engine(
    settings.test_database_url, connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def clear_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


app.dependency_overrides[get_db] = override_get_db


client = TestClient(app)


def test_create_short_url():
    response = client.post("/create", json={"original_url": "https://example.com/"})

    assert response.status_code == 200
    data = response.json()

    assert "short_code" in data
    assert data["original_url"] == "https://example.com/"


def test_same_url_returns_same_code():
    r1 = client.post("/create", json={"original_url": "https://example.com/"}).json()

    r2 = client.post("/create", json={"original_url": "https://example.com/"}).json()

    assert r1["short_code"] == r2["short_code"]


def test_different_urls_get_different_codes():
    r1 = client.post("/create", json={"original_url": "https://example.com/"}).json()

    r2 = client.post("/create", json={"original_url": "https://pujan.pm/"}).json()

    assert r1["short_code"] != r2["short_code"]


def test_redirect_works():
    create = client.post(
        "/create", json={"original_url": "https://example.com/"}
    ).json()

    short_code = create["short_code"]

    r = client.get(f"/{short_code}", follow_redirects=False)

    assert r.status_code == 307
    assert r.headers["location"] == "https://example.com/"


def test_invalid_short_code():
    r = client.get("/doesnotexist")

    assert r.status_code == 404


def test_cache_hits(monkeypatch):
    calls = {"count": 0}

    def fake_get_by_short_code(db, short_code):
        calls["count"] += 1

        class Row:
            original_url = "https://example.com/"

        return Row()

    monkeypatch.setattr("app.main.get_by_short_code", fake_get_by_short_code)

    # first call → DB
    r1 = client.get("/abc123", follow_redirects=False)
    assert r1.headers["location"] == "https://example.com/"
    assert calls["count"] == 1

    # second call → cache
    r2 = client.get("/abc123", follow_redirects=False)
    assert r2.headers["location"] == "https://example.com/"
    assert calls["count"] == 1


def test_cache_eviction():
    cache = LRUCache(capacity=2)

    cache.set("a", 1)
    cache.set("b", 2)
    cache.set("c", 3)

    assert cache.get("a") is None
    assert cache.get("b") == 2
    assert cache.get("c") == 3
