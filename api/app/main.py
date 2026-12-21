"""BillSaathi API entry point.

Independent prototype. Not affiliated with CESC. Synthetic data.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import APP_VERSION, get_settings
from app.core.logging import REQUEST_ID_HEADER, RequestIdMiddleware, configure_logging
from app.core.observability import setup_sentry
from app.routers import health


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging()
    setup_sentry(settings)

    app = FastAPI(
        title="BillSaathi API",
        version=APP_VERSION,
        description="Independent prototype. Not affiliated with CESC. Synthetic data.",
    )
    app.add_middleware(RequestIdMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=["*"],
        expose_headers=[REQUEST_ID_HEADER],
    )
    app.include_router(health.router)
    return app


app = create_app()
