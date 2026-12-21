"""Application settings.

Every value comes from environment variables (or a local `.env` file).
The list of fields mirrors `.env.example` at the repository root; a test
checks that the two stay in sync.
"""

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[3]

APP_VERSION = "0.1.0"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        # Look for .env in the repo root first, then in api/ (later files win).
        env_file=(REPO_ROOT / ".env", REPO_ROOT / "api" / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
        # Treat `FOO=` in .env as "not set" so defaults apply.
        env_ignore_empty=True,
    )

    # ---------- App ----------
    app_env: Literal["local", "preview", "production", "test"] = "local"
    app_timezone: str = "Asia/Kolkata"
    api_base_url: str = "http://localhost:8000"
    cors_origins: str = "http://localhost:3000"

    # ---------- Database ----------
    postgres_user: str | None = None
    postgres_password: SecretStr | None = None
    postgres_db: str | None = None
    database_url: str | None = None
    database_url_direct: str | None = None

    # ---------- LLM ----------
    llm_provider: Literal["gemini", "mistral", "ollama"] = "gemini"
    gemini_api_key: SecretStr | None = None
    gemini_model: str = "gemini-2.5-flash"
    gemini_embed_model: str = "gemini-embedding-001"
    mistral_api_key: SecretStr | None = None
    mistral_model: str = "mistral-small-latest"
    ollama_model: str = "llama3.1:8b"
    llm_daily_budget: int = Field(default=500, ge=0)

    # ---------- Channels ----------
    telegram_bot_token: SecretStr | None = None
    whatsapp_token: SecretStr | None = None
    whatsapp_phone_id: str | None = None
    whatsapp_verify_token: SecretStr | None = None

    # ---------- Email ----------
    resend_api_key: SecretStr | None = None
    smtp_user: str | None = None
    smtp_password: SecretStr | None = None
    email_from: str | None = None

    # ---------- Protection ----------
    turnstile_site_key: str | None = None
    turnstile_secret_key: SecretStr | None = None

    # ---------- Auth and jobs ----------
    jobs_secret: SecretStr | None = None
    auth_secret: SecretStr | None = None
    staff_password: SecretStr | None = None
    manager_password: SecretStr | None = None
    demo_reset_enabled: bool = False

    # ---------- Observability ----------
    sentry_dsn: SecretStr | None = None

    @field_validator("cors_origins")
    @classmethod
    def _strip_origins(cls, value: str) -> str:
        return ",".join(o.strip() for o in value.split(",") if o.strip())

    @property
    def cors_origin_list(self) -> list[str]:
        return [o for o in self.cors_origins.split(",") if o]

    @property
    def migration_database_url(self) -> str | None:
        """URL for Alembic migrations.

        In production this is Supabase's session-mode pooler (port 5432),
        which reaches the database over IPv4 and supports prepared
        statements and DDL. Falls back to DATABASE_URL (local Docker)."""
        return self.database_url_direct or self.database_url


@lru_cache
def get_settings() -> Settings:
    return Settings()
