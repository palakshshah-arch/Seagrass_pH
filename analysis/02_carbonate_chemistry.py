"""Estimate TA and solve open-water carbonate chemistry with PyCO2SYS.

Input CSV needs sst_c, sss, and either dic_umol_kg or pco2_uatm. Direct TA can
be supplied as ta_umol_kg; otherwise the documented Lee-style proxy is used.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import PyCO2SYS as pyco2


def lee_style_ta(salinity: pd.Series, temperature_c: pd.Series) -> pd.Series:
    """Return the project TA proxy in µmol kg⁻¹."""
    return 2305 + 53.97 * (salinity - 35) + 2.74 * (salinity - 35) ** 2 - 1.16 * (temperature_c - 20)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()

    data = pd.read_csv(args.input_csv)
    required = {"sst_c", "sss"}
    if missing := required - set(data.columns):
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    data["ta_umol_kg"] = data.get("ta_umol_kg", lee_style_ta(data["sss"], data["sst_c"]))
    if "dic_umol_kg" in data:
        par2, par2_type = data["dic_umol_kg"], 2
    elif "pco2_uatm" in data:
        par2, par2_type = data["pco2_uatm"], 4
    else:
        raise ValueError("Provide either dic_umol_kg or pco2_uatm.")

    result = pyco2.sys(
        par1=data["ta_umol_kg"],
        par2=par2,
        par1_type=1,
        par2_type=par2_type,
        temperature=data["sst_c"],
        salinity=data["sss"],
    )
    data["ph_total_open"] = result["pH_total"]
    data["pco2_uatm"] = result["pCO2"]
    data["omega_ar_open"] = result["saturation_aragonite"]
    data["revelle_factor"] = result["revelle_factor"]
    data.to_csv(args.output_csv, index=False)


if __name__ == "__main__":
    main()
