"""Clean and monthly-align a raw environmental CSV for the refugia workflow.

Expected columns: date, sst_c, sss, atmospheric_co2_ppm. Additional columns are
preserved. This script does not fabricate the unavailable carbonate observations.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

REQUIRED = {"date", "sst_c", "sss", "atmospheric_co2_ppm"}


def iqr_filter(frame: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Replace numeric outliers outside 1.5 IQR with missing values."""
    result = frame.copy()
    for column in columns:
        q1, q3 = result[column].quantile([0.25, 0.75])
        iqr = q3 - q1
        result.loc[
            (result[column] < q1 - 1.5 * iqr) | (result[column] > q3 + 1.5 * iqr),
            column,
        ] = pd.NA
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()

    data = pd.read_csv(args.input_csv, parse_dates=["date"])
    missing = REQUIRED - set(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    numeric = data.select_dtypes("number").columns.tolist()
    cleaned = iqr_filter(data, numeric).set_index("date").sort_index()
    monthly = cleaned.resample("MS").mean(numeric_only=True).interpolate(limit=1)
    monthly["season"] = monthly.index.month.map(
        lambda month: "Dry" if month in {2, 3, 4} else "Monsoon" if month in {6, 7, 8, 9} else "Transition"
    )
    monthly.to_csv(args.output_csv, index_label="date")


if __name__ == "__main__":
    main()
