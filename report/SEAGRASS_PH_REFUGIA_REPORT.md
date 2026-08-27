# Seagrass Meadows as Localised pH Refugia Against Ocean Acidification

**Condensed research report**  
**Prepared by:** Palaksh Shah  
**Study region:** Gulf of Mannar, India (approximately 8°–9.5°N, 77.5°–79.5°E)  
**Study period:** January 2015–December 2023

This project evaluates whether dense meadows of *Thalassia hemprichii* and *Cymodocea serrulata* can locally improve carbonate chemistry for reef calcifiers exposed to ocean acidification.

> **Evidence note:** This is an unreviewed course-project assessment. Its dashboard-era carbonate record is model-derived/synthetic monthly climatology, not a high-frequency field-observation record. Results are therefore best interpreted as a regional modelling and conservation-scoping exercise.

## Research question and motivation

Ocean acidification is caused by atmospheric carbon dioxide (CO₂) dissolving in seawater. The resulting change in carbonate chemistry lowers pH and can reduce aragonite saturation state (\(\Omega_{ar}\)), making it more difficult for corals, molluscs, and other calcifying organisms to build and maintain calcium-carbonate structures. This pressure is especially consequential in the Gulf of Mannar, a coastal system that supports coral reefs, seagrass habitats, fisheries, and associated coastal livelihoods.

Global emissions reduction remains the only way to limit acidification at its source. However, coastal managers also need local adaptation strategies that can reduce exposure while broader mitigation takes effect. Seagrasses are a candidate nature-based intervention because photosynthesis removes dissolved CO₂ during daylight. If a dense meadow draws down enough CO₂, its water can become less acidic than nearby open water, creating a temporary chemical refuge for co-located calcifiers.

The project addresses a regional evidence gap by asking whether Gulf of Mannar meadows can produce this effect, how it changes by season, how much habitat may provide it, and whether it is likely to persist under moderate and high-emissions scenarios.

## Methods overview

The analysis uses 108 monthly time steps from 2015–2023. It integrates NOAA Mauna Loa atmospheric CO₂ with regional and global oceanographic context from INCOIS/OceanSat-3, INCOIS GODAS, WOA18, GLODAP v2.2023, and NCSCM seagrass mapping. Existing NCSCM products provide meadow extent and density; the project does not perform a new image classification. Meadow pixels are compared with open-water reference pixels approximately 200–500 m seaward of the mapped meadow boundary.

Environmental inputs are quality checked, screened for outliers using interquartile-range criteria, aligned to a monthly time scale, spatially resampled to the study area, and grouped into dry, monsoon, and transition periods. Total alkalinity (TA) is estimated where necessary with a Lee (2006)-style temperature–salinity proxy. PyCO2SYS then solves the carbonate system to estimate pH, seawater pCO₂, \(\Omega_{ar}\), and the Revelle factor.

The central statistic is:

\[
\Delta pH = pH_{\text{meadow}} - pH_{\text{open water}}
\]

A positive value means the meadow is chemically less acidic than the surrounding reference water. The project uses \(\Delta pH > +0.2\) as a refugia threshold and \(\Omega_{ar} > 1.5\) as a practical indicator of favourable conditions for calcifiers. A literature-derived seagrass DIC-drawdown parameterisation represents the photosynthetic meadow effect.

For prediction, the study uses Random Forest regressors (100 trees; maximum depth 12) driven by sea-surface temperature, salinity, TA, DIC, atmospheric CO₂, and month of year. The intended time-aware evaluation trains on earlier observations and holds out 2021–2023. Scenario estimates compare RCP 4.5 and RCP 8.5 forcing.

![Open-water pH time series](figures/ph_timeseries.png)
*Figure 1. Report source figure: temporal evolution of pH.*

## Key findings

### Background acidification and seasonality

The project reports an open-water pH trend of **−0.0018 pH units per year** from 2015–2023 (\(p < 0.01\), \(R^2 = 0.82\)). This indicates a declining background chemical baseline against which local seagrass buffering must operate.

The refuge signal is not uniform over the year. It is strongest during the dry season, when available light supports photosynthetic CO₂ uptake, and is attenuated during the Southwest Monsoon, when turbidity and reduced light limit the effect. The result underscores that a pH refuge is a time-varying process rather than a permanent habitat property.

![Seasonal cycle](figures/seasonal_cycle.png)
*Figure 2. Report source figure: seasonal carbonate-chemistry cycle.*

### Meadow versus open water

Dense meadow canopies are estimated to elevate pH by up to **+0.37 units** during the dry season, within a reported range of approximately +0.10 to +0.45. Dense-meadow \(\Omega_{ar}\) is reported at **4.1–5.0** in the dry period, well above the project’s 1.5 threshold.

The estimated protective window is **9.2 hours per day** during the dry season for conditions exceeding \(\Delta pH > +0.2\). The mapped refuge area is **130 km²**, corresponding to the part of Gulf of Mannar seagrass coverage classified as sufficiently dense to produce a measurable local effect.

![Meadow and open-water comparison](figures/meadow_vs_open.png)
*Figure 3. Report source figure: comparison of carbonate conditions in meadow and open-water settings.*

### Predictive model and future scenarios

The reported Random Forest performance is strong within the project record: \(R^2 = 0.91\) and RMSE = 0.018 pH units for pH, and \(R^2 = 0.88\) with RMSE = 0.14 for \(\Omega_{ar}\). The model is useful for summarising nonlinear relationships among environmental drivers, but it remains an empirical predictor rather than a full hydrodynamic or ecosystem model.

Under RCP 4.5, the report projects a smaller contraction in refuge function, with a refuge window of approximately **7.8 hours per day by 2050** and an estimated 8–12% area reduction. Under RCP 8.5, the decline is larger: approximately **5.5 hours per day** and **98 km²** of refuge area by 2050. These scenario outputs reinforce the central conclusion that seagrass may buffer local conditions but cannot fully offset a worsening global carbon signal.

![Projected pH](figures/ph_projection.png)
*Figure 4. Report source figure: projected pH under future forcing scenarios.*

![Model feature importance](figures/feature_importance.png)
*Figure 5. Report source figure: environmental-driver importance in the Random Forest model.*

## Limitations

The study combines several relevant data sources, carbonate-system calculations, habitat information, and predictive modelling in a coherent regional workflow. Nonetheless, its limitations are substantial:

- The carbonate record is model-derived/synthetic monthly climatology; it lacks direct, paired in-situ validation inside and outside Gulf of Mannar meadows.
- Monthly data do not resolve nighttime respiration, tidal exchange, storms, or other diel and event-scale processes that can reverse or weaken daytime buffering.
- TA is partly proxy-derived, while meadow DIC drawdown is literature-based rather than measured at each local site.
- Coarse salinity products and static habitat coverage do not fully represent patch-scale mixing, future seagrass loss, thermal stress, trawling, or pollution.
- Random Forest projections do not explicitly simulate hydrodynamics, nutrient cycling, seagrass biomass, coral bleaching, or other ecological feedbacks.
- A chemical improvement is not direct evidence of improved calcifier growth, survival, or reproduction.

Future work should deploy high-frequency paired sensors, measure tides and currents, validate TA and DIC directly, quantify biological response, propagate uncertainty, and connect the assessment to coupled hydrodynamic–biogeochemical–seagrass models.

## Significance and conclusion

The project supports a balanced nature-based adaptation argument. Dense seagrass meadows may create local, daylight, and seasonally variable periods of higher pH and aragonite saturation that reduce chemical stress on nearby calcifiers. In the Gulf of Mannar, conserving these habitats could therefore complement coral-reef resilience and coastal-management efforts.

The scenario results set a clear boundary on that benefit: refuge duration and area decline under stronger future forcing. Seagrass conservation is consequently a valuable local adaptation measure, not a replacement for emissions mitigation. The next scientific priority is field validation that determines when, where, and for which organisms these predicted refugia translate into meaningful ecological protection.

## Figure provenance

All embedded figures are existing project assets retained in the repository. Their PDF source versions remain in [`../figures/`](../figures/). The PNG copies in `report/figures/` exist only to enable direct Markdown embedding.
