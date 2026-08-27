"""Estimate pH trend and seasonal group summaries from a prepared monthly CSV."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from scipy.stats import linregress


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()

    data = pd.read_csv(args.input_csv, parse_dates=["date"])
    required = {"date", "season", "ph_total_open", "delta_ph"}
    if missing := required - set(data.columns):
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    elapsed_years = (data["date"] - data["date"].min()).dt.days / 365.25
    trend = linregress(elapsed_years, data["ph_total_open"])
    seasonal = data.groupby("season", observed=True).agg(
        mean_open_ph=("ph_total_open", "mean"),
        mean_delta_ph=("delta_ph", "mean"),
        refugia_fraction=("delta_ph", lambda values: (values > 0.2).mean()),
    )
    result = seasonal.reset_index()
    result["open_ph_trend_per_year"] = trend.slope
    result["open_ph_trend_p_value"] = trend.pvalue
    result.to_csv(args.output_csv, index=False)


if __name__ == "__main__":
    main()
