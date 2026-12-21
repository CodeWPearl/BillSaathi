import pytest
from fastapi.testclient import TestClient

from app.core.config import APP_VERSION, get_settings
from app.core.db import DatabaseNotConfiguredError, ping


def test_health_returns_ok_and_version(client: TestClient) -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["version"] == APP_VERSION


def test_health_sets_request_id_header(client: TestClient) -> None:
    response = client.get("/api/health")
    assert len(response.headers["X-Request-ID"]) == 32


def test_incoming_request_id_is_echoed(client: TestClient) -> None:
    response = client.get("/api/health", headers={"X-Request-ID": "abc-123"})
    assert response.headers["X-Request-ID"] == "abc-123"


def test_health_db_returns_503_when_not_configured(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    def not_configured() -> bool:
        raise DatabaseNotConfiguredError("DATABASE_URL is not set")

    monkeypatch.setattr("app.routers.health.ping", not_configured)
    response = client.get("/api/health/db")
    assert response.status_code == 503
    assert response.json() == {"status": "error", "detail": "database not configured"}


def test_health_db_hides_driver_errors(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    def unreachable() -> bool:
        raise ConnectionError("password=hunter2 host=secret-host")

    monkeypatch.setattr("app.routers.health.ping", unreachable)
    response = client.get("/api/health/db")
    assert response.status_code == 503
    assert "hunter2" not in response.text
    assert response.json()["detail"] == "database unreachable"


def _database_available() -> bool:
    if not get_settings().database_url:
        return False
    try:
        return ping()
    except Exception:
        return False


@pytest.mark.skipif(not _database_available(), reason="no database available")
def test_health_db_ok_with_database(client: TestClient) -> None:
    response = client.get("/api/health/db")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "detail": None}
