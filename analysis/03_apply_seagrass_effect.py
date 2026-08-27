"""Apply a measured or literature-derived meadow DIC drawdown and re-solve chemistry.

Input requires the open-water carbonate columns created by 02_carbonate_chemistry.py
plus dic_umol_kg and dic_drawdown_umol_kg. Drawdown must be locally justified.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import PyCO2SYS as pyco2


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()

    data = pd.read_csv(args.input_csv)
    required = {"ta_umol_kg", "dic_umol_kg", "dic_drawdown_umol_kg", "sst_c", "sss", "ph_total_open"}
    if missing := required - set(data.columns):
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    meadow_dic = data["dic_umol_kg"] - data["dic_drawdown_umol_kg"]
    result = pyco2.sys(
        par1=data["ta_umol_kg"],
        par2=meadow_dic,
        par1_type=1,
        par2_type=2,
        temperature=data["sst_c"],
        salinity=data["sss"],
    )
    data["ph_total_meadow"] = result["pH_total"]
    data["omega_ar_meadow"] = result["saturation_aragonite"]
    data["delta_ph"] = data["ph_total_meadow"] - data["ph_total_open"]
    data["is_refugia"] = data["delta_ph"] > 0.2
    data.to_csv(args.output_csv, index=False)


if __name__ == "__main__":
    main()
