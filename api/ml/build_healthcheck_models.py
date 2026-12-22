"""Build the two tiny dummy models used by GET /api/health/ml.

They are trained on random numbers and mean nothing; they only prove that a
saved model can be loaded and used on the hosting platform. Run from api/:

    uv run python ml/build_healthcheck_models.py

Rebuild them after upgrading scikit-learn or LightGBM.
"""

from pathlib import Path

import joblib
import numpy as np
from lightgbm import LGBMRegressor
from sklearn.ensemble import HistGradientBoostingRegressor

ARTIFACTS = Path(__file__).parent / "artifacts"


def main() -> None:
    rng = np.random.default_rng(42)
    x = rng.random((500, 3))
    y = x @ np.array([1.0, 2.0, 3.0])
    models = {
        "healthcheck_lightgbm": LGBMRegressor(n_estimators=40, random_state=42, verbose=-1),
        "healthcheck_sklearn": HistGradientBoostingRegressor(max_iter=40, random_state=42),
    }
    for name, model in models.items():
        model.fit(x, y)
        path = ARTIFACTS / f"{name}.joblib"
        joblib.dump(model, path, compress=3)
        print(f"{path.name}: {path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
