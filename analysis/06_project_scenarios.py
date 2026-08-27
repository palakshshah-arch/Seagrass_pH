"""Apply documented RCP forcing assumptions to an input feature table.

This script prepares scenario-specific model inputs. It requires a separately
validated trained model and does not imply that an empirical model is a physical
forecast beyond its observed training range.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("model_file", type=Path)
    parser.add_argument("scenario", choices=["rcp45", "rcp85"])
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()

    data = pd.read_csv(args.input_csv)
    warming_c = {"rcp45": 0.5, "rcp85": 1.2}[args.scenario]
    data["sst_c"] = data["sst_c"] + warming_c
    features = ["sst_c", "sss", "ta_umol_kg", "dic_umol_kg", "atmospheric_co2_ppm", "month"]
    if missing := set(features) - set(data.columns):
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    model = joblib.load(args.model_file)
    data["projected_ph"] = model.predict(data[features])
    data["scenario"] = args.scenario
    data.to_csv(args.output_csv, index=False)


if __name__ == "__main__":
    main()
