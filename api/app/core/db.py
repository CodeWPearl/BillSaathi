"""Database engine and session helpers.

We use SQLAlchemy's NullPool: every request opens a fresh connection and
closes it afterwards. On serverless hosting (Vercel) a function instance can
freeze at any time, so a pool of held-open connections would leak. In
production, Supabase's shared pooler (Supavisor, transaction mode, port 6543)
does the pooling for us on the server side.

Transaction-mode poolers hand each transaction to whichever server
connection is free, so server-side prepared statements (which live on one
connection) break. psycopg 3 prepares a query automatically after it runs
5 times; `prepare_threshold=None` turns that off.
"""

from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, text
from sqlalchemy.pool import NullPool
from sqlmodel import Session, create_engine

from app.core.config import get_settings


class DatabaseNotConfiguredError(RuntimeError):
    """Raised when DATABASE_URL is missing."""


class DatabaseUrlInvalidError(RuntimeError):
    """Raised when DATABASE_URL cannot be parsed safely.

    The message must never contain the URL or any part of it."""


def normalise_url(url: str) -> str:
    """Make sure SQLAlchemy uses the psycopg 3 driver.

    Supabase and most providers hand out `postgresql://` or `postgres://` URLs;
    SQLAlchemy would pick psycopg2 for those, which we do not install.
    """
    # An unescaped "@" in the password makes the driver read the rest of the
    # password as the host name, and then print it in its error message.
    if url.count("@") > 1:
        raise DatabaseUrlInvalidError(
            "DATABASE_URL has more than one '@': percent-encode special characters "
            "in the password, or use a password with only letters and digits"
        )
    for prefix in ("postgresql://", "postgres://"):
        if url.startswith(prefix):
            return "postgresql+psycopg://" + url[len(prefix) :]
    return url


CONNECT_ARGS: dict[str, object] = {
    # A cold serverless start plus a far-away pooler can take a few seconds.
    "connect_timeout": 10,
    # Required for transaction-mode poolers (see module docstring).
    "prepare_threshold": None,
}


@lru_cache
def get_engine() -> Engine:
    url = get_settings().database_url
    if not url:
        raise DatabaseNotConfiguredError("DATABASE_URL is not set")
    return create_engine(normalise_url(url), poolclass=NullPool, connect_args=CONNECT_ARGS)


def is_hosted_database(url: str) -> bool:
    """True for the hosted production database. Destructive local-only
    commands (such as db-reset) must refuse to run when this is True."""
    lowered = url.lower()
    return "supabase.co" in lowered or "supabase.com" in lowered


def get_session() -> Iterator[Session]:
    """FastAPI dependency that yields a database session."""
    with Session(get_engine()) as session:
        yield session


def ping() -> bool:
    """Run `SELECT 1`. Raises if the database cannot be reached."""
    with get_engine().connect() as conn:
        return bool(conn.execute(text("SELECT 1")).scalar_one() == 1)
