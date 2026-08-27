# Scientific Pipeline: Seagrass pH Refugia in the Gulf of Mannar

**Project lead:** Palaksh Shah  
**Study period:** January 2015–December 2023  
**Region:** Gulf of Mannar, India (approximately 8°–9.5°N, 77.5°–79.5°E)

## Evidence status and intended use

This repository preserves an unreviewed course-project analysis. Its dashboard-era carbonate chemistry record is primarily model-derived/synthetic monthly climatology, supplemented by public environmental products. The NOAA Mauna Loa CO₂ series is the external observational record used directly in the project. Results are appropriate for method development, communication, and conservation scoping; they are not a substitute for peer-reviewed, high-frequency paired field measurements.

## Pipeline at a glance

```text
Study area and habitat definition
  -> Monthly environmental record
  -> Quality control and standardisation
  -> Carbonate-system input estimation
  -> PyCO2SYS carbonate calculations
  -> Seagrass DIC-drawdown effect
  -> Trend, seasonal, duration, and area analysis
  -> Random Forest prediction
  -> RCP scenario projection
```

## 1. Study area and habitat definition

The study covers the Gulf of Mannar, India, a coastal system containing coral reefs and seagrass meadows. The focal meadow species are *Thalassia hemprichii* and *Cymodocea serrulata*.

Existing NCSCM seagrass extent and density polygons provide the habitat mask. This project **does not perform a new seagrass classification from satellite imagery**. Instead, it identifies mapped meadow pixels and compares them with open-water reference pixels placed approximately 200–500 m seaward of each mapped meadow boundary. This design aims to compare local meadow chemistry with nearby ambient water while avoiding a distant reference site with unrelated regional conditions.

Canopy density is central to interpretation: dense canopies, described as LAI ≥ 4 in the project materials, are expected to create the strongest photosynthetic CO₂ drawdown and were used to identify the most likely refuge areas.

## 2. Data ingestion and monthly record construction

The project assembles a 108-step monthly record for 2015–2023. The following sources are used for forcing, environmental context, validation context, and habitat mapping.

| Source | Origin and content | Spatial resolution stated in project materials | Temporal resolution or coverage | Role |
|---|---|---:|---|---|
| NOAA Mauna Loa CO₂ | NOAA atmospheric CO₂ record in `data/co2_mauna_loa.csv` | Station record; not gridded | Monthly series used over 2015–2023 | External observed atmospheric CO₂ forcing/context |
| INCOIS / OceanSat-3 SST | Regional sea-surface-temperature product; MODIS fills stated gaps | 1 km | Monthly-aligned 2015–2023 record | Thermal driver and model feature |
| MODIS SST | Satellite product used to fill OceanSat-3 gaps | Not specified in available project materials | Applied only where OceanSat-3 gaps occur | Completes SST time series |
| INCOIS GODAS SSS | Sea-surface-salinity product | 0.5°; bilinearly resampled to 1 km | Monthly-aligned 2015–2023 record | Salinity driver and alkalinity proxy input |
| WOA18 | World Ocean Atlas temperature and salinity climatology | Not specified in available project materials | Seasonal climatological context | Cross-checks/context for regional T/S fields |
| GLODAP v2.2023 | Global ocean biogeochemical and carbon observations | Discrete observations; no common grid resolution recorded here | Validation/context; project materials cite n=47 TA comparison points | Carbon-system calibration/validation context |
| NCSCM mapping | Seagrass extent and density from IRS LISS-III / RESOURCESAT-2 | 23.5 m | Static mapping layer used for the study period | Meadow mask, canopy-density class, and area estimation |

All sources are transformed to a common monthly analytical record. Variables represented in the dashboard-era array include year, month, season, SST, SSS, TA, open-water pH and \(\Omega_{ar}\), DIC, meadow pH and \(\Omega_{ar}\), \(\Delta pH\), atmospheric CO₂, and seawater pCO₂.

## 3. Data quality, processing, and seasonal assignment

The preparation workflow applies the following operations:

1. **Quality control:** screen each input for implausible or missing values before integration.
2. **Outlier handling:** use interquartile-range (IQR) thresholds to flag and remove outliers.
3. **Temporal alignment:** aggregate or align inputs to one monthly record for each month from January 2015 through December 2023.
4. **Spatial preparation:** interpolate or resample the available gridded information to the Gulf of Mannar study domain; GODAS salinity is bilinearly resampled from 0.5° to 1 km in the documented workflow.
5. **Integration:** join physical, carbon, atmospheric, and habitat variables into a consistent multi-variable table.
6. **Seasonal grouping:** classify months as dry (primarily February–April), monsoon (June–September), or transition (remaining months).

These procedures make heterogeneous products comparable, but they do not create new field observations. Monthly aggregation also means that diurnal photosynthesis–respiration cycles, tide-driven exchange, and extreme events cannot be resolved directly.

## 4. Derived variables and carbonate-system calculation

### 4.1 Inputs

The carbonate-system calculation uses total alkalinity (TA), dissolved inorganic carbon (DIC) or CO₂ forcing as available, temperature, salinity, pressure, and atmospheric/seawater CO₂ context. PyCO2SYS is the thermodynamic framework used to solve the linked seawater carbonate equilibria.

**Total alkalinity (TA)** represents seawater’s acid-neutralising capacity. Where direct values are unavailable, the study uses a Lee (2006)-style temperature/salinity proxy:

\[
TA = 2305 + 53.97(S - 35) + 2.74(S - 35)^2 - 1.16(T - 20)
\]

where \(S\) is salinity and \(T\) is temperature. The project materials report a GLODAP comparison with a +6.2 ± 10.3 µmol kg⁻¹ TA bias; proxy uncertainty is a material source of downstream uncertainty.

**Dissolved inorganic carbon (DIC)** is the total seawater pool of dissolved CO₂, bicarbonate, and carbonate. It is a core carbonate-system state variable and is reduced in the meadow representation to simulate photosynthetic uptake.

### 4.2 Outputs

PyCO2SYS produces the following linked outputs:

| Variable | Definition | Inputs that determine it in this workflow | Interpretation |
|---|---|---|---|
| pH | Log-scale measure of hydrogen-ion activity | TA, DIC/CO₂ pair, temperature, salinity, pressure, dissociation constants | Lower pH indicates greater acidification |
| pCO₂ | CO₂ partial pressure in seawater | Same carbonate-system inputs | Indicates CO₂ state and air–sea exchange tendency |
| \(\Omega_{ar}\) | Aragonite saturation state | Carbonate-ion concentration derived by PyCO2SYS, calcium availability, temperature/salinity | Higher values generally indicate more favourable conditions for aragonitic calcifiers |
| Revelle factor | Sensitivity of seawater pCO₂ to a DIC change | Solved carbonate system | Higher sensitivity means lower buffering capacity |
| \(\Delta pH\) | \(pH_{\text{meadow}} - pH_{\text{open water}}\) | Separately solved meadow and open-water pH | Positive values identify local meadow buffering |

The project applies two pragmatic thresholds: \(\Delta pH > +0.2\) defines a refugia window, and \(\Omega_{ar} > 1.5\) denotes chemically favourable conditions for calcifiers. These are analytical thresholds used for comparison, not universal biological cut-offs.

## 5. Applying the seagrass effect

The analysis first represents open-water chemistry. It then applies a literature-derived DIC-drawdown parameterisation for Indo-Pacific seagrass to represent daylight photosynthetic CO₂ uptake inside a meadow. PyCO2SYS re-solves the carbonate state after that adjustment.

The meadow effect is quantified as:

\[
\Delta pH = pH_{\text{meadow}} - pH_{\text{open water}}
\]

This approach captures the expected mechanism—photosynthesis lowers DIC and shifts carbonate equilibrium toward higher pH and \(\Omega_{ar}\)—but it rests on an assumed drawdown rather than direct Gulf of Mannar DIC measurements. Its strongest effect is expected in dense, shallow, relatively low-flushing habitat during high-light periods.

## 6. Trend, seasonal, duration, and spatial analysis

The processed record supports four descriptive analyses:

- **Long-term trend:** linear regression estimates the 2015–2023 open-water pH trend. The project reports −0.0018 pH units per year (\(p < 0.01\), \(R^2 = 0.82\)).
- **Seasonality:** one-way ANOVA and seasonal summaries compare dry, monsoon, and transition conditions.
- **Refuge duration:** the daily number of hours exceeding \(\Delta pH > +0.2\) is used as the local protection-window metric.
- **Refuge area:** the mapped dense-canopy habitat meeting the refuge condition is summarized in km².

Reported baseline findings include a maximum dry-season \(\Delta pH\) of +0.37, a 9.2 h/day dry-season refuge window, dense-meadow \(\Omega_{ar}\) of approximately 4.1–5.0, and 130 km² of refuge area.

## 7. Predictive model

The project uses Random Forest regression to predict pH and \(\Omega_{ar}\). The configuration is:

| Setting | Value |
|---|---|
| Algorithm | Random Forest Regressor |
| Estimators | 100 |
| Maximum tree depth | 12 |
| Input features | SST, SSS, TA, DIC, atmospheric CO₂, month of year |
| Targets | pH and \(\Omega_{ar}\) |
| Evaluation design | Earlier period for training; temporal hold-out ending in 2021–2023 |

Random Forest was selected to capture nonlinear environmental relationships and tolerate correlated inputs. The reported results are \(R^2 = 0.91\), RMSE = 0.018 for pH and \(R^2 = 0.88\), RMSE = 0.14 for \(\Omega_{ar}\). Dashboard material attributes a large share of importance jointly to TA and DIC, while the underlying charts also emphasise SST, SSS, CO₂, and seasonality.

These figures measure performance on the project’s model-derived record. They do not establish out-of-domain performance under future conditions or independent in-situ field conditions.

## 8. Scenario projection

RCP 4.5 and RCP 8.5 trajectories are used to impose future warming/CO₂ conditions on the predictive framework. The final outputs are projected pH, \(\Omega_{ar}\), refuge duration, and refuge area.

The manuscript-focused results describe projections to 2050:

| Scenario | Projected refuge duration | Projected spatial result |
|---|---:|---|
| RCP 4.5 | About 7.8 h/day | Estimated 8–12% area decrease |
| RCP 8.5 | About 5.5 h/day | Refuge area decreases from 130 to about 98 km² |

Some legacy dashboard cards reference 2100; this repository treats the manuscript’s 2050 framing as the primary reported scenario horizon. Neither scenario should be interpreted as a deterministic forecast: both depend on forcing assumptions, proxy inputs, static habitat assumptions, and empirical-model extrapolation.

## 9. Current limitations

1. **No direct paired field validation:** the project does not include high-frequency in-situ TA, DIC, pH, and \(\Omega_{ar}\) measurements inside and outside the same Gulf of Mannar meadow.
2. **Synthetic/model-derived climatology:** the monthly carbonate record cannot resolve daily, tidal, storm, or episodic upwelling behaviour.
3. **TA proxy uncertainty:** the Lee-style relationship introduces uncertainty into the carbonate calculation.
4. **Literature-based DIC drawdown:** the local photosynthetic effect is parameterised rather than measured at each site.
5. **Nocturnal reversal omitted:** respiration and calcification may reduce or reverse the daytime pH benefit, but are not dynamically modelled.
6. **Static meadow coverage:** future habitat change from warming, trawling, pollution, disease, or physical damage is not represented.
7. **Coarse salinity resolution:** the 0.5° salinity product cannot resolve patch-scale water exchange around meadows.
8. **Empirical-model limits:** Random Forest projections omit circulation, nutrient cycling, biomass change, bleaching, and other biogeochemical feedbacks.
9. **No direct biological endpoint:** chemistry is assessed, but calcifier growth, survival, reproduction, and recruitment are not measured.

## 10. Future scope

The most important next step is field validation. A strengthened study would:

- deploy high-frequency, paired sensors in meadow interiors and adjacent open water;
- measure tides, currents, flushing, light, temperature, salinity, TA, DIC, pH, and pCO₂ together;
- collect direct TA/DIC samples to calibrate and evaluate the proxy;
- conduct controlled or field experiments on coral, oyster, and other calcifier responses;
- propagate uncertainty from source data, alkalinity estimation, carbon constants, and biological drawdown through every output; and
- couple hydrodynamic, biogeochemical, and dynamic seagrass models to represent water exchange, nutrient cycling, biomass, and future habitat change.

## 11. How the framework could be extended

Several practical extensions would turn this into a stronger reusable research framework:

1. **Apply the design to another reef system.** Retain the paired meadow/open-water comparison, but substitute a locally validated habitat map, regional T/S data, and a locally relevant monitoring design.
2. **Replace synthetic carbonate values with sensors.** Build an openly versioned field dataset from autonomous pH/pCO₂ loggers and discrete TA/DIC samples, using this model as the pre-deployment baseline.
3. **Develop a validated public tool later.** A new dashboard could be rebuilt after independent validation, with uncertainty intervals and data-provenance labels exposed to users.
4. **Use Random Forest as a benchmark.** Compare it with mechanistic carbonate, hydrodynamic, or coupled ecosystem models rather than treating it as the final predictive approach.
5. **Add ecological outcomes.** Relate chemical refuge duration to calcification, larval recruitment, or growth measurements to determine whether the predicted chemical signal delivers biological protection.
6. **Support conservation prioritisation.** Combine validated refuge persistence, connectivity, meadow condition, and restoration feasibility into a transparent site-ranking framework.

## 12. Repository outputs

| Location | Purpose |
|---|---|
| `report/SEAGRASS_PH_REFUGIA_REPORT.md` | Short, figure-supported research summary |
| `data/co2_mauna_loa.csv` | External observed atmospheric CO₂ record |
| `figures/` | Full retained figure set, including original PDF figures |
| `manuscript/` | Original project manuscript and supplement |
| `analysis/` | Compact standalone scripts that express the documented stages |
| `README.md` | Repository entry point and structure overview |

For scientific reuse, cite the original underlying data providers and treat the results in this repository as preliminary unless they are independently reproduced and field validated.


