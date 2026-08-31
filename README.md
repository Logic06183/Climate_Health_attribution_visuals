# Climate_Health_attribution_visuals

Publication-quality diagrams for climate and health attribution methods: how heat exposure is linked to health outcomes, and where statistical and machine learning approaches fit in that chain.

Everything here is generated from Python. The SVGs in `diagrams/` are build outputs, so edit the scripts rather than the vectors.

## Diagrams

| File | Shows |
|---|---|
| `01_DLNM_framework.svg` | Distributed lag non-linear model structure |
| `02_Transformer_DLNM_hybrid.svg` | Transformer and DLNM hybrid architecture |
| `03_GNN_spatial_attribution.svg` | Graph neural network for spatial attribution |
| `04_causal_ML_framework.svg` | Causal machine learning framework |
| `05_end_to_end_pipeline.svg` | End to end analysis pipeline |
| `06_explainable_AI_workflow.svg` | Explainable AI workflow, SHAP based |

## Building

```bash
pip install -r requirements.txt
python scripts/generate_all_diagrams.py   # conceptual and methods figures
python scripts/generate_ml_diagrams.py    # machine learning figures
```

Individual figures can be built from their numbered script in `scripts/`. Figures are drawn at 300 dpi for print.

## Documentation

`CONCEPTUAL_FRAMEWORK.md` sets out the attribution framework the diagrams illustrate. `DIAGRAM_INDEX.md` maps each figure to its script. `ML_INNOVATIONS.md` covers the machine learning methods shown.

## Context

Methods figures for heat and health work at the [HE²AT Center](https://www.he2at.com/), Wits Planetary Health Research. No participant data is used or stored here.

## Licence

MIT, see `LICENSE`.
