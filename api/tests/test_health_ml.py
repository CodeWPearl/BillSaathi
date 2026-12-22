import subprocess
import sys

import pytest
from fastapi.testclient import TestClient

from app.core.mlcheck import ARTIFACTS, check_library


def test_health_ml_loads_both_models_and_predicts(client: TestClient) -> None:
    response = client.get("/api/health/ml")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    for name in ("sklearn", "lightgbm"):
        # The dummy target is x1 + 2*x2 + 3*x3, so 0.5 everywhere is about 3.
        assert body["libraries"][name]["prediction"] == pytest.approx(3.0, abs=0.5)


def test_health_ml_reports_a_broken_library_without_details(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    def broken(name: str) -> None:
        raise OSError("libgomp.so.1: cannot open shared object file")

    monkeypatch.setattr("app.core.mlcheck.importlib.import_module", broken)
    response = client.get("/api/health/ml")
    assert response.status_code == 503
    assert response.json()["libraries"]["lightgbm"]["detail"] == "OSError"
    assert "libgomp" not in response.text


def test_missing_artifact_is_an_error_not_a_crash() -> None:
    assert check_library("sklearn", "does_not_exist.joblib").status == "error"


def test_healthcheck_models_stay_small() -> None:
    for path in ARTIFACTS.glob("healthcheck_*.joblib"):
        assert path.stat().st_size < 200 * 1024


def test_app_start_does_not_import_ml_libraries() -> None:
    code = (
        "import sys, app.main; "
        "sys.exit(any(m in sys.modules for m in ('sklearn', 'lightgbm', 'pandas')))"
    )
    assert subprocess.run([sys.executable, "-c", code], check=False).returncode == 0
