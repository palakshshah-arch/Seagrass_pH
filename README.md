# Seagrass pH Refugia in the Gulf of Mannar

This repository is a cleaned research archive for **“Seagrass Meadows as Localised pH Refugia Against Ocean Acidification.”** It examines whether dense Gulf of Mannar seagrass meadows may locally increase pH and aragonite saturation relative to nearby open water.

**Prepared by:** Palaksh Shah  
**Study period:** 2015–2023  
**Evidence status:** Unreviewed course-project analysis. The carbonate record is primarily model-derived/synthetic monthly climatology; the NOAA Mauna Loa CO₂ series is externally observed. See [`PIPELINE.md`](PIPELINE.md) before reusing results.

## Repository layout

| Location | Contents |
|---|---|
| [`report/`](report/) | Condensed report in Markdown, LaTeX, and compiled PDF formats |
| [`report/figures/`](report/figures/) | PNG copies selected for Markdown embedding |
| [`data/`](data/) | Raw external CO₂ input |
| [`figures/`](figures/) | Complete retained source figure collection |
| [`manuscript/`](manuscript/) | Original manuscript and supplementary PDF |
| [`analysis/`](analysis/) | Small standalone Python workflow scripts and Python dependencies |
| [`PIPELINE.md`](PIPELINE.md) | Complete methods, provenance, limitations, and extension guide |

## Start here

1. Read [`report/SEAGRASS_PH_REFUGIA_REPORT.md`](report/SEAGRASS_PH_REFUGIA_REPORT.md) for the short research summary.
2. Read [`PIPELINE.md`](PIPELINE.md) for detailed data and method provenance.
3. Use the scripts in [`analysis/`](analysis/) only after supplying appropriately licensed, field-validated input data with the columns each script expects.

## Analysis setup

Create a virtual environment and install the documented packages:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r analysis\requirements.txt
```

The scripts intentionally do not recreate unavailable synthetic dashboard inputs or claim to reproduce the reported results from the CO₂ CSV alone. They provide compact, inspectable stages for a future validated dataset:

1. `01_prepare_monthly_data.py` — clean and monthly-align environmental data.
2. `02_carbonate_chemistry.py` — estimate TA and solve open-water chemistry.
3. `03_apply_seagrass_effect.py` — apply an explicitly provided DIC drawdown.
4. `04_trend_and_seasonality.py` — summarise trend and seasonal refuge conditions.
5. `05_train_random_forest.py` — train/evaluate temporally split Random Forest models.
6. `06_project_scenarios.py` — prepare RCP-style scenario inputs for a validated model.

## Important limitations

Do not treat the results as direct field confirmation. The project lacks paired high-frequency in-situ validation, direct local TA/DIC calibration, and biological-response measurements. Scenario outputs use static habitat assumptions and empirical-model extrapolation. See the limitations and future-scope sections in [`PIPELINE.md`](PIPELINE.md).
