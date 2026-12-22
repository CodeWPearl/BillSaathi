"""Health checks: app, database and ML runtime."""

import logging
from typing import Literal

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.core.config import APP_VERSION, Settings, get_settings
from app.core.db import DatabaseNotConfiguredError, DatabaseUrlInvalidError, ping
from app.core.mlcheck import LibraryCheck, check_all

router = APIRouter(prefix="/api/health", tags=["health"])
logger = logging.getLogger(__name__)


class HealthResponse(BaseModel):
    status: Literal["ok"]
    version: str
    env: str


class DbHealthResponse(BaseModel):
    status: Literal["ok", "error"]
    detail: str | None = None


class MlHealthResponse(BaseModel):
    status: Literal["ok", "error"]
    libraries: dict[str, LibraryCheck]


@router.get("", response_model=HealthResponse)
def health(settings: Settings = Depends(get_settings)) -> HealthResponse:  # noqa: B008
    return HealthResponse(status="ok", version=APP_VERSION, env=settings.app_env)


@router.get("/db", response_model=DbHealthResponse)
def health_db() -> DbHealthResponse | JSONResponse:
    try:
        ping()
    except DatabaseNotConfiguredError:
        body = DbHealthResponse(status="error", detail="database not configured")
        return JSONResponse(status_code=503, content=body.model_dump())
    except DatabaseUrlInvalidError as exc:
        # No traceback here: the message alone is safe to log.
        logger.error("database health check failed: %s", exc)
        body = DbHealthResponse(status="error", detail="database url invalid")
        return JSONResponse(status_code=503, content=body.model_dump())
    except Exception:
        # Never leak connection strings or driver messages to the client.
        logger.exception("database health check failed")
        body = DbHealthResponse(status="error", detail="database unreachable")
        return JSONResponse(status_code=503, content=body.model_dump())
    return DbHealthResponse(status="ok")


@router.get("/ml", response_model=MlHealthResponse)
def health_ml() -> MlHealthResponse | JSONResponse:
    libraries = check_all()
    if all(check.status == "ok" for check in libraries.values()):
        return MlHealthResponse(status="ok", libraries=libraries)
    body = MlHealthResponse(status="error", libraries=libraries)
    return JSONResponse(status_code=503, content=body.model_dump())
