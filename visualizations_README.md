# Scientific Visualizations for Climate Health Attribution

This worktree is dedicated to developing scientific visualizations and figures for climate health attribution research.

## Directory Structure

```
visualizations/
├── scripts/          # Python/R scripts for generating figures
├── notebooks/        # Jupyter notebooks for exploratory visualization
├── figures/          # Generated publication-quality figures
├── styles/           # Custom matplotlib/ggplot2 styles
└── data/            # Processed data for visualization (gitignored)
```

## Visualization Types

- Time series plots (temperature, health outcomes)
- Spatial maps (heat exposure, mortality rates)
- Attribution plots (risk ratios, attributable fractions)
- Statistical diagrams (forest plots, regression diagnostics)
- Multi-panel figures for publications

## Best Practices

- Use vector formats (SVG, PDF) for publication
- Follow journal-specific style guidelines
- Document data sources and processing steps
- Include reproducible code for all figures
- Version control figure generation scripts

## Tools

- **Python**: matplotlib, seaborn, plotly, cartopy
- **R**: ggplot2, sf, tmap
- **Design**: Inkscape, Adobe Illustrator for post-processing

## Getting Started

1. Create your visualization scripts in `scripts/`
2. Use notebooks for exploration in `notebooks/`
3. Output final figures to `figures/`
4. Commit scripts and notebooks, not generated figures
