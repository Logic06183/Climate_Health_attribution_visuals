# ML-Enhanced Heat-Health Attribution Diagrams

## Quick Start

**Generate all diagrams** (takes ~3 seconds):
```bash
cd scripts
python generate_ml_diagrams.py
```

**Output**: 5 publication-ready diagrams (SVG + PNG) in `figures/`

---

## What's Included

### 5 Comprehensive Diagrams

1. **ML-Enhanced Attribution Framework** - How ML integrates at each stage
2. **Methods Comparison** - Traditional vs ML vs Hybrid approaches
3. **Deep Learning Architecture** - ConvLSTM + Attention technical design
4. **Explainable AI Workflow** - SHAP, LIME, and interpretability
5. **Spatial-Temporal Pipeline** - End-to-end data processing

### Supporting Files

- **Scripts**: 6 Python files (~2,400 lines of documented code)
- **Documentation**: 3 comprehensive guides
- **Figures**: 10 files (5 SVG + 5 PNG, 300 DPI)

---

## Features

### Publication Quality
- ✅ 300 DPI resolution
- ✅ Vector SVG for infinite scaling
- ✅ Colorblind-safe palettes
- ✅ Professional typography

### Figma Optimized
- ✅ Clean layer structure
- ✅ Editable text (not converted to paths)
- ✅ Organized groups
- ✅ Easy color modification

### Scientifically Accurate
- ✅ Based on 2024-2025 research
- ✅ Proper ML terminology
- ✅ Validated methods
- ✅ Appropriate use cases

---

## ML Innovations

### Methods Integrated
- **Deep Learning**: CNN, LSTM, ConvLSTM, Transformers
- **Ensemble**: XGBoost, Random Forest
- **Generative**: GANs for counterfactuals
- **Explainable AI**: SHAP, LIME, Attention
- **Spatial-Temporal**: Multi-scale processing
- **Transfer Learning**: Cross-city adaptation

### Applications
- Climate downscaling (CNN)
- Counterfactual generation (GAN)
- Exposure prediction (ConvLSTM)
- Health outcome modeling (Neural Networks)
- Vulnerability mapping (Random Forest + SHAP)
- Early warning systems (Ensemble forecasting)

---

## Usage

### View Diagrams
```bash
# PNG files (preview)
open figures/ml_01_enhanced_framework.png

# SVG files (editable)
open figures/ml_01_enhanced_framework.svg
```

### Edit in Figma
1. Open Figma
2. File → Import
3. Select SVG file
4. All elements are editable

### Edit in Illustrator
1. Open Adobe Illustrator
2. File → Open
3. Select SVG file
4. Use Direct Selection Tool (A) to edit

### Regenerate Individual Diagram
```bash
cd scripts
python ml_03_deep_learning_architecture.py
```

### Customize
```python
# Open any ml_XX_*.py file
# Modify colors, text, layout
# Run script to regenerate

# Example: Change colors
colors = {
    'climate': '#YOUR_COLOR',
    'ml': '#YOUR_COLOR',
}
```

---

## Documentation

- **ML_DIAGRAMS_GUIDE.md** - Comprehensive 600+ line guide
  - Detailed diagram descriptions
  - Design principles
  - Customization instructions
  - Troubleshooting

- **ML_DIAGRAMS_SUMMARY.md** - Project completion report
  - What was built
  - How it was optimized
  - Technical details
  - Future enhancements

- **README_ML_DIAGRAMS.md** - This file (quick reference)

---

## File Locations

### Scripts
```
scripts/ml_01_enhanced_framework.py
scripts/ml_02_methods_comparison.py
scripts/ml_03_deep_learning_architecture.py
scripts/ml_04_explainable_ai_workflow.py
scripts/ml_05_spatial_temporal_pipeline.py
scripts/generate_ml_diagrams.py
```

### Figures
```
figures/ml_01_enhanced_framework.svg|.png
figures/ml_02_methods_comparison.svg|.png
figures/ml_03_deep_learning_architecture.svg|.png
figures/ml_04_explainable_ai_workflow.svg|.png
figures/ml_05_spatial_temporal_pipeline.svg|.png
```

---

## Requirements

### Required (Already Installed)
- matplotlib >= 3.5.0
- numpy >= 1.21.0
- scipy >= 1.7.0

### Optional (For ML Extensions)
- scikit-learn, xgboost, shap
- tensorflow or pytorch
- pandas, seaborn

See `requirements.txt` for details.

---

## Color Palette

All diagrams use colorblind-safe colors:

- **Blue**: Climate/Data (#4E79A7, #0173B2)
- **Orange**: ML/Spatial (#F28E2B, #DE8F05)
- **Red**: Temporal (#E15759)
- **Teal**: Fusion (#76B7B2, #029E73)
- **Green**: Prediction (#59A14F, #1B9E77)
- **Purple**: Traditional (#B07AA1, #7570B3)
- **Yellow**: Accent (#EDC948, #ECE133)

Tested with protanopia, deuteranopia, and tritanopia.

---

## Use Cases

### Research
- Grant proposals (Diagram #1)
- Methods sections (Diagram #2)
- Technical papers (Diagram #3)
- Review articles (All)

### Education
- ML workshops (Diagrams #3, #4)
- Epidemiology courses (Diagram #1)
- Data science training (Diagram #5)

### Operations
- System architecture (Diagram #5)
- Stakeholder communication (Diagram #4)
- Regulatory submissions (Diagram #4)

---

## Diagram Selection Guide

| Your Need | Use This Diagram |
|-----------|------------------|
| Show big picture ML integration | #1: Enhanced Framework |
| Choose between methods | #2: Methods Comparison |
| Specify ML architecture | #3: Deep Learning Architecture |
| Explain model transparency | #4: Explainable AI Workflow |
| Document system pipeline | #5: Spatial-Temporal Pipeline |

---

## Quick Customization

### Change Colors
```python
# In any ml_XX_*.py file
colors = {
    'your_category': '#HEX_COLOR',
}
```

### Adjust Spacing
```python
stage1_y = 10.5  # Vertical position
col_x = 2.0      # Horizontal position
```

### Modify Text
```python
ax.text(x, y, 'Your New Text',
        fontsize=12, fontweight='bold')
```

### Add Elements
```python
# Box
box = FancyBboxPatch((x, y), width, height,
                     boxstyle="round,pad=0.1",
                     edgecolor=color, facecolor=color,
                     alpha=0.2, linewidth=2)
ax.add_patch(box)

# Arrow
arrow = FancyArrowPatch((x1, y1), (x2, y2),
                        arrowstyle='->', mutation_scale=20,
                        linewidth=2, color='black')
ax.add_patch(arrow)
```

---

## Troubleshooting

**Issue**: Text too small
```python
fontsize=12  # Increase from 8-9
```

**Issue**: Elements overlap
```python
stage1_y = 11.0  # Increase spacing
col_spacing = 0.5  # More horizontal space
```

**Issue**: SVG won't import to Figma
- Update matplotlib: `pip install --upgrade matplotlib`
- Try opening SVG in browser first to verify
- Check file isn't corrupted

---

## Citation

When using these diagrams:

```bibtex
@software{ml_heat_health_diagrams_2025,
  title = {ML-Enhanced Heat-Health Attribution Framework Diagrams},
  author = {Climate-Health Attribution Team},
  year = {2025},
  version = {1.0}
}
```

---

## Examples

### Example 1: Grant Proposal
Use **Diagram #1** (Enhanced Framework) to show how your proposed study will integrate ML at each stage of the attribution pipeline.

### Example 2: Methods Justification
Use **Diagram #2** (Methods Comparison) to justify why you chose a hybrid DLNM-ML approach over traditional methods.

### Example 3: Technical Specification
Use **Diagram #3** (Deep Learning Architecture) to document your ConvLSTM model architecture in supplementary materials.

### Example 4: Stakeholder Meeting
Use **Diagram #4** (Explainable AI Workflow) to explain how XAI methods ensure model transparency and trustworthiness.

### Example 5: System Documentation
Use **Diagram #5** (Spatial-Temporal Pipeline) to document your operational heat-health early warning system.

---

## Next Steps

1. **Generate diagrams**: `python generate_ml_diagrams.py`
2. **Review outputs**: Check `figures/` directory
3. **Import to Figma**: Edit as needed
4. **Use in publications**: Cite appropriately
5. **Customize**: Modify scripts for your specific needs

---

## Support

- **Detailed Guide**: See `ML_DIAGRAMS_GUIDE.md`
- **Project Summary**: See `ML_DIAGRAMS_SUMMARY.md`
- **Code Comments**: Read inline documentation in scripts
- **Examples**: Check existing traditional diagrams in `figures/`

---

## Key Achievements

✅ **5 publication-ready diagrams** integrating ML into heat-health attribution
✅ **2,400+ lines** of well-documented Python code
✅ **Figma-optimized** SVG structure for easy editing
✅ **Colorblind-safe** palette throughout
✅ **300 DPI** publication quality
✅ **Scientifically accurate** based on 2024-2025 research
✅ **Comprehensive documentation** (3 guides, 1,000+ lines)

---

**Status**: Production Ready ✅
**Version**: 1.0
**Date**: October 2025
**Quality**: Publication Grade

---

**Quick Command Reference**:
```bash
# Generate all diagrams
python generate_ml_diagrams.py

# Generate single diagram
python ml_01_enhanced_framework.py

# View output
open ../figures/ml_01_enhanced_framework.png

# Edit in Figma
# File → Import → Select SVG
```

---

For comprehensive information, see **ML_DIAGRAMS_GUIDE.md**
