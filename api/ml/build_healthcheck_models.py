"""Build the tiny dummy model used by GET /api/health/ml.

It is trained on random numbers and means nothing; it only proves that a
saved model can be loaded and used on the hosting platform. Run from api/:

    uv run python ml/build_healthcheck_models.py

Rebuild it after upgrading scikit-learn.
"""

from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor

ARTIFACTS = Path(__file__).parent / "artifacts"


def main() -> None:
    rng = np.random.default_rng(42)
    x = rng.random((500, 3))
    y = x @ np.array([1.0, 2.0, 3.0])
    model = HistGradientBoostingRegressor(max_iter=40, random_state=42).fit(x, y)
    path = ARTIFACTS / "healthcheck_sklearn.joblib"
    joblib.dump(model, path, compress=3)
    print(f"{path.name}: {path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
