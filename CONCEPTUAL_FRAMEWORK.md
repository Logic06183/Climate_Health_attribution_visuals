# Heat Health Attribution Modeling: Conceptual Framework

## Overview

This document outlines a comprehensive conceptual framework for heat health attribution modeling based on the latest research advances in climate epidemiology (2024-2025). The framework integrates sophisticated climate modeling with epidemiological analysis to quantify heat-related health impacts attributable to anthropogenic climate change.

---

## 1. Core Methodological Approach

### 1.1 Distributed Lag Non-Linear Models (DLNM)

**Foundation**: The primary statistical framework uses DLNMs to model the temperature-mortality relationship, capturing:
- **Non-linear exposure-response dependencies**: Temperature effects are not linear (e.g., threshold effects, U-shaped or J-shaped curves)
- **Delayed (lagged) effects**: Heat impacts can manifest over multiple days
- **Bi-dimensional function space**: Cross-basis functions describe relationships along both temperature and lag dimensions

**Key Features**:
- Flexible modeling of temperature-response curves
- Captures immediate and delayed mortality effects
- Accounts for harvesting/mortality displacement
- Implemented in R using the `dlnm` package

### 1.2 Multi-Country Multi-City (MCC) Framework

**Collaborative Approach**: Leverages the MCC Collaborative Research Network methodology:
- Standardized methods across heterogeneous populations
- Two-stage meta-analytical design
- Identification of vulnerability patterns
- Time-varying exposure-response relationships

---

## 2. Attribution Framework

### 2.1 Counterfactual Method

**Core Principle**: Calculate excess deaths attributable to climate change by comparing:
- **Factual scenario**: Observed climate conditions with anthropogenic forcing
- **Counterfactual scenario**: Climate conditions without anthropogenic forcing

**Mathematical Approach**:
```
Attributable Deaths = Deaths(factual) - Deaths(counterfactual)
Attributable Fraction = [Deaths(factual) - Deaths(counterfactual)] / Deaths(factual)
```

### 2.2 Health Impact Function

**Components**:
1. **Risk coefficient**: From epidemiological exposure-response relationships (DLNM-derived)
2. **Baseline mortality rate**: Age-specific death rates in the population
3. **Exposed population**: Number of people experiencing temperature exposures
4. **Temperature anomaly**: Difference between factual and counterfactual scenarios

**Formula**:
```
Impact = Population × Baseline_Rate × [exp(β × Temperature_Anomaly) - 1]
```

---

## 3. Data Requirements

### 3.1 Health Data

**Mortality Data**:
- Daily all-cause or cause-specific mortality counts
- Age-stratified mortality (particularly 65+, vulnerable groups)
- Geographic resolution: city/regional level
- Temporal coverage: Multi-decadal (ideally 20-30+ years)

**Population Data**:
- Age-structured population estimates
- Demographic projections for future scenarios
- Socioeconomic indicators (GDP, Gini index, urbanization)

### 3.2 Climate Data

**Observational Data**:
- Daily mean, maximum, minimum temperatures
- Humidity (for heat index/apparent temperature calculations)
- Spatial coverage matching health data regions
- High-quality station data or gridded reanalysis (ERA5)

**Climate Model Data**:
- **Factual runs**: All forcings (including anthropogenic)
- **Counterfactual runs**: Natural forcings only
- Sources: CMIP6 detection and attribution runs
- Variables: Surface temperature, humidity

**Future Projections**:
- SSP scenarios (SSP1-2.6, SSP2-4.5, SSP3-7.0, SSP5-8.5)
- Downscaled/bias-corrected data for regional analysis

### 3.3 Auxiliary Data

**Urban Characteristics**:
- Population density
- Green space coverage
- Air quality (PM2.5, O3)
- Urban heat island intensity
- Infrastructure and adaptation measures

---

## 4. Statistical Methods and Modeling Pipeline

### 4.1 Stage 1: Location-Specific Analysis

**Step 1: Define Temperature-Mortality Relationship**
```
Model: Quasi-Poisson GLM with DLNM cross-basis
Outcome: Daily mortality counts
Predictor: Temperature (mean/max with lag structure)
Controls:
  - Seasonality (natural splines of time)
  - Day of week
  - Long-term trends
  - Air pollution (if available)
```

**Parameters**:
- Lag period: 0-21 days (or 0-14 days for shorter lags)
- Temperature knots: Positioned at percentiles of temperature distribution
- Lag knots: Natural cubic splines with 3-4 df

**Output**: Location-specific coefficients describing full temperature-lag-response surface

**Step 2: Calculate Attributable Mortality**
- Identify temperature exposures above/below optimal temperature
- Apply risk coefficients to observed vs counterfactual temperature series
- Sum excess deaths over study period

### 4.2 Stage 2: Meta-Analysis

**Pooling Estimates**:
- Random-effects or mixed-effects meta-analysis
- Account for between-location heterogeneity
- Explore effect modification by location characteristics

**Meta-Regression**:
- Investigate vulnerability factors:
  - Socioeconomic indicators
  - Climate zone/acclimatization
  - Urban characteristics
  - Healthcare access
  - Adaptation measures

### 4.3 Time-Varying Models

**Approach**: Extend DLNMs to allow coefficients to vary over time
- Penalized splines of time interaction terms
- Captures changes in vulnerability/adaptation
- Requires longer time series (20-30+ years)

**Applications**:
- Assess temporal trends in heat vulnerability
- Quantify adaptation effectiveness
- Inform future projection assumptions

---

## 5. Key Analytical Considerations

### 5.1 Reference Temperature

**Minimum Mortality Temperature (MMT)**:
- Location-specific optimal temperature
- Typically corresponds to 75th-90th percentile of temperature distribution
- Can be time-varying in long-term analyses

### 5.2 Heat Wave vs Non-Heat Wave Days

**Definitions**:
- Heat wave: Typically 2-3+ consecutive days above threshold
- Threshold: 90th, 95th, or 97.5th percentile of temperature distribution
- Account for both heat wave and non-heat wave heat-related mortality

### 5.3 Vulnerability Assessment

**Effect Modifiers**:
- Age (65+, 75+, 85+)
- Pre-existing conditions (cardiovascular, respiratory, diabetes, mental health)
- Socioeconomic status
- Access to air conditioning
- Urban vs rural
- Social isolation

---

## 6. Attribution Pathways

### 6.1 Event Attribution

**Question**: How much did climate change increase the likelihood or intensity of a specific heat event?

**Method**:
- Compare event probability in factual vs counterfactual climate
- Use extreme value theory or climate model ensembles
- Calculate probability ratio or intensity change

### 6.2 Trend Attribution

**Question**: What fraction of heat-related mortality is attributable to long-term temperature trends from climate change?

**Method**:
- Compare observed temperature trends to counterfactual (natural-only forcing)
- Apply observed temperature-mortality relationship
- Calculate attributable fraction over time period

### 6.3 Total Burden Attribution

**Question**: What is the total heat-related mortality burden due to anthropogenic climate change?

**Method**:
- Use full factual vs counterfactual temperature time series
- Apply DLNM-derived risk functions
- Sum attributable deaths across all days/locations

---

## 7. Future Projections Framework

### 7.1 Projection Components

**Climate Scenarios**:
- SSP-based warming scenarios (1.5°C, 2°C, 3°C, 4°C)
- Time horizons: 2030s, 2050s, 2080s, 2100

**Demographic Scenarios**:
- Population growth and aging
- Urbanization trends
- Migration patterns

**Adaptation Scenarios**:
- **No adaptation**: Current vulnerability maintained
- **Partial adaptation**: Gradual reduction in vulnerability
- **Full adaptation**: Complete acclimatization to new temperature distributions

### 7.2 Projection Methodology

**Approach 1: Stationary Vulnerability**
- Apply current temperature-mortality relationships to future climate
- Assumes no change in vulnerability over time
- Provides upper bound on impacts

**Approach 2: Dynamic Vulnerability**
- Extrapolate observed trends in vulnerability
- Account for historical adaptation
- More realistic but uncertain

**Approach 3: Scenario-Based Adaptation**
- Model explicit adaptation interventions
- Heat action plans, infrastructure changes, behavioral adaptation
- Requires strong assumptions about future adaptation

---

## 8. Uncertainty Quantification

### 8.1 Sources of Uncertainty

**Climate Uncertainty**:
- Model spread in temperature projections
- Internal climate variability
- Downscaling/bias correction errors

**Epidemiological Uncertainty**:
- Exposure-response function estimation
- Confounding and model specification
- Temporal extrapolation of vulnerability

**Population Uncertainty**:
- Demographic projection errors
- Changes in population distribution

**Adaptation Uncertainty**:
- Magnitude and timing of adaptation
- Effectiveness of interventions

### 8.2 Propagation Methods

- Monte Carlo simulation
- Ensemble projections (multi-model, multi-scenario)
- Sensitivity analyses for key parameters
- Bootstrapping for statistical uncertainty

---

## 9. Implementation Pipeline

### Phase 1: Data Collection and Preparation
1. Assemble mortality time series
2. Obtain gridded/station temperature data
3. Extract climate model simulations (factual/counterfactual)
4. Compile covariates and vulnerability indicators

### Phase 2: Baseline Analysis
1. Fit location-specific DLNMs
2. Validate models (in-sample, out-of-sample)
3. Characterize temperature-mortality relationships
4. Identify MMT and high-risk temperature ranges

### Phase 3: Attribution Analysis
1. Generate counterfactual temperature scenarios
2. Calculate attributable mortality (factual vs counterfactual)
3. Pool estimates across locations
4. Conduct vulnerability meta-regression

### Phase 4: Future Projections
1. Apply relationships to SSP scenarios
2. Incorporate demographic changes
3. Model adaptation scenarios
4. Quantify uncertainties

### Phase 5: Validation and Sensitivity
1. Compare with other attribution studies
2. Test sensitivity to modeling choices
3. Validate with independent datasets
4. Assess robustness of conclusions

---

## 10. Key Research Advances (2024-2025)

### Recent Findings

**European Heat Mortality (2024)**:
- 62,775 heat-related deaths across 654 regions (32 countries)
- Early warning models predict health emergencies 1+ weeks in advance
- Real-time mortality surveillance enables adaptive public health response

**Refined Attribution Methods (2025)**:
- Improved counterfactual scenario derivation
- Better accounting for changing vulnerability
- Separate impacts during vs outside heat waves
- Integration of extreme event attribution with epidemiology

**Multi-City Evidence**:
- 37% of heat-related deaths (1991-2018) attributable to climate change
- Analysis of 732 locations in 43 countries
- Strong evidence of declining vulnerability in some regions (adaptation)

---

## 11. Software and Tools

### R Packages
- `dlnm`: Distributed lag non-linear models
- `mixmeta`: Meta-analysis and meta-regression
- `gnm`: Generalized non-linear models
- `mgcv`: Generalized additive models (alternative framework)
- `attrib`: Direct attribution calculation functions

### Python Tools
- `xarray`, `pandas`: Data manipulation
- `statsmodels`: Statistical modeling
- Climate model processing: `cdo`, `nco` via subprocess

### Climate Data Sources
- CMIP6 data portals (ESGF nodes)
- ERA5 reanalysis (Copernicus Climate Data Store)
- ISIMIP bias-corrected climate data

---

## 12. Validation and Quality Control

### Model Validation
- **In-sample**: Check residuals for autocorrelation, overdispersion
- **Out-of-sample**: Hold-out validation, cross-validation
- **Comparison**: Benchmark against published results for similar regions

### Sensitivity Analyses
- Alternative lag structures
- Different df for temperature and lag splines
- Alternative reference temperatures (MMT definition)
- Inclusion/exclusion of covariates

### Data Quality Checks
- Completeness of mortality and temperature data
- Outlier detection and treatment
- Consistency across data sources

---

## 13. Ethical and Communication Considerations

### Uncertainty Communication
- Clearly present uncertainty ranges
- Avoid false precision
- Distinguish between different sources of uncertainty

### Policy Relevance
- Emphasize actionable insights
- Link findings to adaptation planning
- Consider co-benefits of heat mitigation strategies

### Equity Dimensions
- Highlight vulnerable populations
- Address disparities in exposure and vulnerability
- Consider environmental justice implications

---

## References and Further Reading

**Key Methodological Papers**:
- Gasparrini et al. (2010) - Distributed lag non-linear models. Statistics in Medicine.
- Vicedo-Cabrera et al. (2021) - The burden of heat-related mortality attributable to recent human-induced climate change. Nature Climate Change.
- Gasparrini et al. (2015) - Temporal variation in heat–mortality associations. Environmental Health Perspectives.

**Recent Studies**:
- Heat-related mortality in Europe during 2024 and health emergency forecasting (Nature Medicine, 2025)
- Refining methods for attributing health impacts to climate change: Zürich case study (Climatic Change, 2025)
- MCC Collaborative Research Network publications (2015-present)

**Climate Attribution**:
- Philip et al. (2020) - Rapid attribution of extreme weather events. Environmental Research Letters.
- Otto et al. (2020) - Challenges to understanding extreme weather changes. Nature Geoscience.

---

## Appendix A: Glossary

**Attributable Fraction (AF)**: The proportion of health outcomes attributable to a specific exposure (climate change)

**Cross-basis**: A bi-dimensional function space describing relationships along both predictor and lag dimensions

**Counterfactual**: A hypothetical scenario (climate without anthropogenic influence) used for comparison

**DLNM**: Distributed Lag Non-Linear Model

**MMT**: Minimum Mortality Temperature - the optimal temperature with lowest mortality risk

**MCC**: Multi-Country Multi-City Collaborative Research Network

**SSP**: Shared Socioeconomic Pathway - climate projection scenarios

**RR**: Relative Risk - ratio of risk at a given temperature to risk at reference temperature

---

## Appendix B: Checklist for Implementation

- [ ] Mortality data assembled (daily counts, age-stratified)
- [ ] Temperature data obtained (observational, high quality)
- [ ] Climate model data downloaded (factual/counterfactual)
- [ ] Covariates compiled (demographics, air quality, etc.)
- [ ] R/Python environment configured with required packages
- [ ] Location-specific DLNMs fitted and validated
- [ ] Temperature-mortality relationships characterized
- [ ] Counterfactual analysis completed
- [ ] Attribution estimates calculated
- [ ] Meta-analysis conducted
- [ ] Sensitivity analyses performed
- [ ] Uncertainty quantified
- [ ] Results documented and visualized
- [ ] Findings peer-reviewed and validated

---

**Document Version**: 1.0
**Last Updated**: October 17, 2025
**Status**: Initial Framework - Ready for Implementation Planning
