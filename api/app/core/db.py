"""Database engine and session helpers.

We use SQLAlchemy's NullPool: every request opens a fresh connection and
closes it afterwards. On serverless hosting (Vercel) a function instance can
freeze at any time, so a pool of held-open connections would leak. Neon's
pooled endpoint (PgBouncer) does the pooling for us on the server side.
"""

from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, text
from sqlalchemy.pool import NullPool
from sqlmodel import Session, create_engine

from app.core.config import get_settings


class DatabaseNotConfiguredError(RuntimeError):
    """Raised when DATABASE_URL is missing."""


def normalise_url(url: str) -> str:
    """Make sure SQLAlchemy uses the psycopg 3 driver.

    Neon and most providers hand out `postgresql://` or `postgres://` URLs;
    SQLAlchemy would pick psycopg2 for those, which we do not install.
    """
    for prefix in ("postgresql://", "postgres://"):
        if url.startswith(prefix):
            return "postgresql+psycopg://" + url[len(prefix) :]
    return url


@lru_cache
def get_engine() -> Engine:
    url = get_settings().database_url
    if not url:
        raise DatabaseNotConfiguredError("DATABASE_URL is not set")
    return create_engine(
        normalise_url(url),
        poolclass=NullPool,
        # Neon can take a few seconds to wake from sleep.
        connect_args={"connect_timeout": 10},
    )


def get_session() -> Iterator[Session]:
    """FastAPI dependency that yields a database session."""
    with Session(get_engine()) as session:
        yield session


def ping() -> bool:
    """Run `SELECT 1`. Raises if the database cannot be reached."""
    with get_engine().connect() as conn:
        return bool(conn.execute(text("SELECT 1")).scalar_one() == 1)
