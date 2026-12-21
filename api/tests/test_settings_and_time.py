import re
from datetime import UTC, datetime, timedelta, timezone

import pytest
from sqlalchemy.pool import NullPool

from app.core.config import REPO_ROOT, Settings
from app.core.db import CONNECT_ARGS, get_engine, is_hosted_database, normalise_url
from app.core.timeutil import NaiveDatetimeError, ensure_utc, format_local, to_local, utcnow

# ---------- time helper ----------


def test_utcnow_is_aware_utc() -> None:
    now = utcnow()
    assert now.tzinfo is not None
    assert now.utcoffset() == timedelta(0)


def test_to_local_converts_to_kolkata() -> None:
    noon_utc = datetime(2026, 1, 15, 12, 0, tzinfo=UTC)
    local = to_local(noon_utc, "Asia/Kolkata")
    assert (local.hour, local.minute) == (17, 30)  # IST is UTC+5:30


def test_format_local() -> None:
    value = datetime(2026, 12, 21, 12, 0, tzinfo=UTC)
    assert format_local(value, tz="Asia/Kolkata") == "21 Dec 2026, 05:30 PM"


def test_ensure_utc_rejects_naive() -> None:
    with pytest.raises(NaiveDatetimeError):
        ensure_utc(datetime(2026, 1, 1, 0, 0))


def test_ensure_utc_converts_other_offsets() -> None:
    ist = timezone(timedelta(hours=5, minutes=30))
    value = datetime(2026, 1, 1, 5, 30, tzinfo=ist)
    assert ensure_utc(value) == datetime(2026, 1, 1, 0, 0, tzinfo=UTC)


# ---------- settings ----------


def _settings(**env: str) -> Settings:
    return Settings(_env_file=None, **env)  # type: ignore[arg-type]


def test_settings_defaults() -> None:
    s = _settings()
    assert s.app_timezone == "Asia/Kolkata"
    assert s.llm_provider == "gemini"
    assert s.gemini_embed_model == "gemini-embedding-001"
    assert s.demo_reset_enabled is False


def test_model_names_come_from_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_MODEL", "my-test-model")
    monkeypatch.setenv("MISTRAL_MODEL", "my-mistral")
    s = _settings()
    assert s.gemini_model == "my-test-model"
    assert s.mistral_model == "my-mistral"


def test_cors_origins_parsed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CORS_ORIGINS", "http://localhost:3000, https://example.vercel.app ,")
    assert _settings().cors_origin_list == [
        "http://localhost:3000",
        "https://example.vercel.app",
    ]


def test_secrets_are_hidden_in_repr(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "super-secret-value")
    s = _settings()
    assert "super-secret-value" not in repr(s)
    assert s.gemini_api_key is not None
    assert s.gemini_api_key.get_secret_value() == "super-secret-value"


def test_migration_url_prefers_direct(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:p@pooler.example.com:6543/db")
    monkeypatch.setenv("DATABASE_URL_DIRECT", "postgresql://u:p@pooler.example.com:5432/db")
    assert _settings().migration_database_url == "postgresql://u:p@pooler.example.com:5432/db"


def test_env_example_matches_settings() -> None:
    """Every variable in .env.example has a Settings field and vice versa."""
    text = (REPO_ROOT / ".env.example").read_text(encoding="utf-8")
    names = {m.lower() for m in re.findall(r"^([A-Z][A-Z0-9_]*)=", text, flags=re.MULTILINE)}
    assert names == set(Settings.model_fields)


def test_env_example_has_no_secret_values() -> None:
    text = (REPO_ROOT / ".env.example").read_text(encoding="utf-8")
    allowed_defaults = {"APP_TIMEZONE": "Asia/Kolkata"}
    for line in text.splitlines():
        if not line or line.startswith("#"):
            continue
        name, _, value = line.partition("=")
        assert value == allowed_defaults.get(name, ""), f"{name} must not have a value"


# ---------- db url ----------


def test_engine_uses_nullpool_and_no_prepared_statements(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:p@localhost:5432/db")
    engine = get_engine()
    assert isinstance(engine.pool, NullPool)
    assert engine.url.drivername == "postgresql+psycopg"
    assert CONNECT_ARGS["prepare_threshold"] is None


@pytest.mark.parametrize(
    ("url", "hosted"),
    [
        ("postgresql://postgres.abc:pw@aws-0-ap-south-1.pooler.supabase.com:6543/postgres", True),
        ("postgresql://postgres:pw@db.abcdefgh.supabase.co:5432/postgres", True),
        ("postgresql+psycopg://billsaathi:pw@localhost:5432/billsaathi", False),
    ],
)
def test_is_hosted_database(url: str, hosted: bool) -> None:
    assert is_hosted_database(url) is hosted


@pytest.mark.parametrize(
    ("given", "expected"),
    [
        ("postgres://u:p@h/db", "postgresql+psycopg://u:p@h/db"),
        ("postgresql://u:p@h/db", "postgresql+psycopg://u:p@h/db"),
        ("postgresql+psycopg://u:p@h/db", "postgresql+psycopg://u:p@h/db"),
    ],
)
def test_normalise_url(given: str, expected: str) -> None:
    assert normalise_url(given) == expected
