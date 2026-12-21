"""Time helpers.

Rule: store every timestamp as timezone-aware UTC; convert to the display
timezone (APP_TIMEZONE, Asia/Kolkata) only when showing it to a person.
"""

from datetime import UTC, datetime
from zoneinfo import ZoneInfo

from app.core.config import get_settings


class NaiveDatetimeError(ValueError):
    """Raised when a datetime without timezone information is passed in."""


def utcnow() -> datetime:
    """Current time as an aware UTC datetime. Use this instead of datetime.now()."""
    return datetime.now(UTC)


def ensure_utc(value: datetime) -> datetime:
    """Convert an aware datetime to UTC. Naive datetimes are rejected, not guessed."""
    if value.tzinfo is None or value.utcoffset() is None:
        raise NaiveDatetimeError("naive datetime; attach a timezone before storing")
    return value.astimezone(UTC)


def to_local(value: datetime, tz: str | None = None) -> datetime:
    """Convert an aware datetime to the display timezone."""
    zone = ZoneInfo(tz or get_settings().app_timezone)
    return ensure_utc(value).astimezone(zone)


def format_local(value: datetime, fmt: str = "%d %b %Y, %I:%M %p", tz: str | None = None) -> str:
    """Format an aware datetime for display, e.g. '21 Dec 2026, 05:30 PM'."""
    return to_local(value, tz).strftime(fmt)
