"""Train temporally split Random Forest models for pH and aragonite saturation."""

from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

FEATURES = ["sst_c", "sss", "ta_umol_kg", "dic_umol_kg", "atmospheric_co2_ppm", "month"]
TARGETS = ["ph_total_open", "omega_ar_open"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("metrics_csv", type=Path)
    parser.add_argument("model_dir", type=Path)
    args = parser.parse_args()

    data = pd.read_csv(args.input_csv, parse_dates=["date"])
    data["month"] = data["date"].dt.month
    if missing := set(FEATURES + TARGETS) - set(data.columns):
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    train, test = data[data["date"].dt.year < 2021], data[data["date"].dt.year >= 2021]
    args.model_dir.mkdir(parents=True, exist_ok=True)
    metrics = []
    for target in TARGETS:
        model = RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42)
        model.fit(train[FEATURES], train[target])
        joblib.dump(model, args.model_dir / f"{target}_random_forest.joblib")
        prediction = model.predict(test[FEATURES])
        metrics.append(
            {
                "target": target,
                "r2": r2_score(test[target], prediction),
                "rmse": mean_squared_error(test[target], prediction) ** 0.5,
                **dict(zip(FEATURES, model.feature_importances_, strict=True)),
            }
        )
    pd.DataFrame(metrics).to_csv(args.metrics_csv, index=False)


if __name__ == "__main__":
    main()
