"""Optional Sentry error tracking.

Only activates when SENTRY_DSN is set AND the sentry-sdk package is installed.
It is not a default dependency, because we only use Sentry if a free plan
without a card is available.
"""

import importlib
import logging

from app.core.config import Settings

logger = logging.getLogger(__name__)


def setup_sentry(settings: Settings) -> bool:
    if settings.sentry_dsn is None:
        return False
    try:
        sentry_sdk = importlib.import_module("sentry_sdk")
    except ImportError:
        logger.warning("SENTRY_DSN is set but sentry-sdk is not installed; skipping")
        return False
    sentry_sdk.init(
        dsn=settings.sentry_dsn.get_secret_value(),
        environment=settings.app_env,
        traces_sample_rate=0.0,  # errors only; keeps us well inside free quotas
        send_default_pii=False,
    )
    return True
