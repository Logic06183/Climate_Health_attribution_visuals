# Heat Health Attribution: Conceptual Diagrams Guide

This directory contains Python scripts to generate scientific conceptual diagrams explaining heat health attribution methods and DLNM (Distributed Lag Non-Linear Models).

## Overview

These diagrams are designed for:
- Scientific presentations
- Grant proposals
- Methods sections in papers
- Educational materials
- Stakeholder communication

## Generated Diagrams

### 1. Conceptual Framework (`01_conceptual_framework.py`)
**Purpose**: Overall framework showing how climate data, exposure assessment, and epidemiological models connect to produce attribution results.

**Key Components**:
- Climate data (observed vs. counterfactual)
- Exposure assessment metrics
- Epidemiological modeling (DLNM)
- Health outcomes
- Attribution metrics (AN, AF, RR)
- Sources of uncertainty

**Use Case**: Introduction slides, overview of methodology

---

### 2. Exposure-Response Relationships (`02_exposure_response.py`)
**Purpose**: Illustrates the non-linear temperature-mortality relationship and lag effects.

**Panels**:
- A: Temperature-Mortality Curve (U-shaped/J-shaped)
  - Shows MMT (Minimum Mortality Temperature)
  - Cold and heat effects
  - 95% confidence intervals
- B: Distributed Lag Structure
  - Heat: immediate, short lag
  - Cold: delayed, longer lag
- C: 3D Exposure-Lag-Response Surface
  - Combined temperature and lag dimensions

**Use Case**: Methods section, explaining DLNM inputs

---

### 3. Attribution Pathway (`03_attribution_pathway.py`)
**Purpose**: Shows the causal pathway from anthropogenic forcing to health outcomes, comparing factual vs. counterfactual scenarios.

**Components**:
- **Factual World**: Anthropogenic forcing → Climate change → Heat exposure → Health impacts (N₁)
- **Counterfactual World**: Natural variability only → Pre-industrial climate → Lower exposure → Health impacts (N₀)
- **Attribution Metrics**:
  - Attributable Number: AN = N₁ - N₀
  - Attributable Fraction: AF = (N₁ - N₀) / N₁
  - Relative Risk: RR = N₁ / N₀

**Use Case**: Explaining attribution logic, results interpretation

---

### 4. DLNM Methodology (`04_dlnm_methodology.py`)
**Purpose**: Detailed explanation of how DLNM works, including mathematical framework and workflow.

**Sections**:
- Mathematical model and cross-basis function
- Temperature basis functions (natural cubic splines)
- Lag basis functions (polynomial/spline)
- 3D cross-basis surface visualization
- 5-step workflow: Data → Cross-basis → Fit → Predict → Attribution
- R package `dlnm` functions
- Advantages and limitations

**Use Case**: Methods section, technical presentations, training materials

---

## Setup

### Installation

1. Ensure you have Python 3.8+ installed
2. Install required packages:

```bash
pip install -r requirements.txt
```

Required packages:
- matplotlib >= 3.5.0
- numpy >= 1.21.0
- scipy >= 1.7.0

### Directory Structure

```
visualizations/
├── scripts/
│   ├── 01_conceptual_framework.py
│   ├── 02_exposure_response.py
│   ├── 03_attribution_pathway.py
│   ├── 04_dlnm_methodology.py
│   └── generate_all_diagrams.py
├── figures/
│   ├── *.svg  (vector format for publications)
│   └── *.png  (raster format for presentations)
├── notebooks/
├── styles/
└── data/
```

## Usage

### Generate Individual Diagrams

Run any script directly:

```bash
cd scripts
python 01_conceptual_framework.py
python 02_exposure_response.py
python 03_attribution_pathway.py
python 04_dlnm_methodology.py
```

### Generate All Diagrams at Once

```bash
cd scripts
python generate_all_diagrams.py
```

This will create both SVG and PNG versions in the `figures/` directory.

### Output Formats

Each script generates two formats:
- **SVG**: Vector format, scalable, ideal for publications
- **PNG**: Raster format at 300 DPI, good for presentations and web

## Customization

### Colors
All scripts use consistent color schemes:
- Red (`#d62728`): Climate/heat-related components
- Blue (`#1f77b4`): Counterfactual/methods
- Orange (`#ff7f0e`): Exposure metrics
- Green (`#2ca02c`): Health outcomes/results

### Resolution
Change DPI in each script:
```python
fig, ax = plt.subplots(figsize=(14, 10), dpi=300)  # Change dpi value
```

### Font Sizes
Adjust font sizes for different use cases:
- Presentations: Increase by 2-4 points
- Posters: Increase by 4-8 points
- Publications: Keep current sizes

## Attribution Framework Background

### Key Concepts

**DLNM (Distributed Lag Non-Linear Models)**:
- Models temperature-mortality relationships
- Captures non-linear effects (U-shaped curves)
- Accounts for delayed effects (lag structure)
- Uses cross-basis functions (tensor product of exposure × lag)

**Counterfactual Climate**:
- Pre-industrial conditions
- Natural variability only (solar, volcanic)
- Derived from climate model ensembles (e.g., CMIP6)

**Attribution Metrics**:
- **Attributable Number (AN)**: Absolute deaths attributable to climate change
- **Attributable Fraction (AF)**: Proportion of deaths attributable to climate change
- **Relative Risk (RR)**: How many times higher risk is with climate change

### Recent Applications

These methods have been applied to:
- European heat mortality (2024): 62,775 deaths attributed to heat
- Multi-city studies using MCC collaborative database
- Real-time health impact forecasting systems

## References

### Methodology Papers

1. Gasparrini, A. (2011). Distributed lag non-linear models. *Statistics in Medicine*, 30(21), 2623-2632.

2. Gasparrini, A., et al. (2015). Mortality risk attributable to high and low ambient temperature. *The Lancet*, 386(9991), 369-375.

3. Vicedo-Cabrera, A. M., et al. (2021). The burden of heat-related mortality attributable to recent human-induced climate change. *Nature Climate Change*, 11(6), 492-500.

### Software

- R package `dlnm`: https://github.com/gasparrini/dlnm
- Documentation: https://cran.r-project.org/web/packages/dlnm/

## Contributing

When adding new diagrams:
1. Follow naming convention: `##_descriptive_name.py`
2. Generate both SVG and PNG outputs
3. Use consistent color schemes
4. Include comprehensive comments
5. Add figure description to this guide
6. Update `generate_all_diagrams.py` script list

---

**Last Updated**: 2025-10-17
**Version**: 1.0
