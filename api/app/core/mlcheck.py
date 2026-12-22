"""Proves that the ML libraries load and predict on the hosting platform.

Heavy libraries are imported inside the functions, never at module level, so
endpoints that do not need them stay fast. Only trusted artifacts committed to
this repository are loaded: joblib files can run code when opened.
"""

import importlib
import logging
from pathlib import Path
from time import perf_counter
from typing import Literal

from pydantic import BaseModel

logger = logging.getLogger(__name__)

ARTIFACTS = Path(__file__).resolve().parents[2] / "ml" / "artifacts"
SAMPLE = [[0.5, 0.5, 0.5]]


class LibraryCheck(BaseModel):
    status: Literal["ok", "error"]
    version: str | None = None
    import_ms: float | None = None
    load_ms: float | None = None
    prediction: float | None = None
    detail: str | None = None


def _ms_since(start: float) -> float:
    return round((perf_counter() - start) * 1000, 1)


def check_library(module: str, artifact: str) -> LibraryCheck:
    """Import `module`, load its dummy model and make one prediction."""
    try:
        start = perf_counter()
        version = str(importlib.import_module(module).__version__)
        import_ms = _ms_since(start)

        import joblib
        import numpy as np

        start = perf_counter()
        model = joblib.load(ARTIFACTS / artifact)
        load_ms = _ms_since(start)
        prediction = round(float(model.predict(np.array(SAMPLE))[0]), 4)
    except Exception as exc:
        logger.exception("ml health check failed for %s", module)
        # The type name is enough for a caller; the full error is in the log.
        return LibraryCheck(status="error", detail=type(exc).__name__)
    return LibraryCheck(
        status="ok",
        version=version,
        import_ms=import_ms,
        load_ms=load_ms,
        prediction=prediction,
    )


def check_all() -> dict[str, LibraryCheck]:
    # scikit-learn goes first: LightGBM imports it, so the LightGBM import time
    # is the extra cost on top of scikit-learn.
    return {
        "sklearn": check_library("sklearn", "healthcheck_sklearn.joblib"),
        "lightgbm": check_library("lightgbm", "healthcheck_lightgbm.joblib"),
    }
