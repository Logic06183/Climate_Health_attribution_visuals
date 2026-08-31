"""
Conceptual Framework for Heat Health Attribution
Illustrates the overall framework connecting climate, exposure, and health outcomes
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
from pathlib import Path

# Figures are written relative to this script, so the working directory does not matter.
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Set up figure with high DPI for publication quality
fig, ax = plt.subplots(figsize=(14, 10), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

# Define colors
color_climate = '#d62728'  # Red for climate
color_exposure = '#ff7f0e'  # Orange for exposure
color_health = '#2ca02c'  # Green for health
color_methods = '#1f77b4'  # Blue for methods
color_light = '#f0f0f0'  # Light gray for background

# Title
ax.text(5, 9.5, 'Heat Health Attribution Framework',
        fontsize=20, fontweight='bold', ha='center', va='top')

# ===== CLIMATE DATA COMPONENT =====
climate_box = FancyBboxPatch((0.3, 7), 2, 1.5,
                             boxstyle="round,pad=0.1",
                             edgecolor=color_climate, facecolor=color_climate, alpha=0.2, linewidth=2)
ax.add_patch(climate_box)
ax.text(1.3, 8.2, 'Climate Data', fontsize=14, fontweight='bold', ha='center', color=color_climate)
ax.text(1.3, 7.8, '• Observed temperature', fontsize=9, ha='center')
ax.text(1.3, 7.5, '• Climate models', fontsize=9, ha='center')
ax.text(1.3, 7.2, '• Reanalysis data', fontsize=9, ha='center')

# ===== COUNTERFACTUAL CLIMATE =====
counter_box = FancyBboxPatch((0.3, 5), 2, 1.5,
                             boxstyle="round,pad=0.1",
                             edgecolor=color_climate, facecolor=color_climate, alpha=0.1,
                             linewidth=2, linestyle='--')
ax.add_patch(counter_box)
ax.text(1.3, 6.2, 'Counterfactual Climate', fontsize=14, fontweight='bold', ha='center', color=color_climate)
ax.text(1.3, 5.8, '• Pre-industrial', fontsize=9, ha='center')
ax.text(1.3, 5.5, '• Natural variability', fontsize=9, ha='center')
ax.text(1.3, 5.2, '• Without forcing', fontsize=9, ha='center')

# ===== EXPOSURE ASSESSMENT =====
exposure_box = FancyBboxPatch((3.5, 6), 2.5, 2.5,
                              boxstyle="round,pad=0.1",
                              edgecolor=color_exposure, facecolor=color_exposure, alpha=0.2, linewidth=2)
ax.add_patch(exposure_box)
ax.text(4.75, 8.1, 'Exposure Assessment', fontsize=14, fontweight='bold', ha='center', color=color_exposure)
ax.text(4.75, 7.7, '• Heat metrics (Tmax, Tmin)', fontsize=9, ha='center')
ax.text(4.75, 7.4, '• Apparent temperature', fontsize=9, ha='center')
ax.text(4.75, 7.1, '• Heat wave definition', fontsize=9, ha='center')
ax.text(4.75, 6.8, '• Spatial resolution', fontsize=9, ha='center')
ax.text(4.75, 6.5, '• Population exposure', fontsize=9, ha='center')
ax.text(4.75, 6.2, '• Vulnerable groups', fontsize=9, ha='center')

# ===== EPIDEMIOLOGICAL MODELS =====
epi_box = FancyBboxPatch((6.8, 6), 2.5, 2.5,
                         boxstyle="round,pad=0.1",
                         edgecolor=color_methods, facecolor=color_methods, alpha=0.2, linewidth=2)
ax.add_patch(epi_box)
ax.text(8.05, 8.1, 'Epidemiological Models', fontsize=14, fontweight='bold', ha='center', color=color_methods)
ax.text(8.05, 7.7, '• DLNM (Distributed Lag', fontsize=9, ha='center')
ax.text(8.05, 7.45, '  Non-Linear Models)', fontsize=9, ha='center')
ax.text(8.05, 7.05, '• Exposure-response', fontsize=9, ha='center')
ax.text(8.05, 6.75, '  functions', fontsize=9, ha='center')
ax.text(8.05, 6.4, '• Lag effects', fontsize=9, ha='center')
ax.text(8.05, 6.1, '• Confounders', fontsize=9, ha='center')

# ===== HEALTH OUTCOMES =====
health_box = FancyBboxPatch((3.5, 3), 2.5, 2,
                            boxstyle="round,pad=0.1",
                            edgecolor=color_health, facecolor=color_health, alpha=0.2, linewidth=2)
ax.add_patch(health_box)
ax.text(4.75, 4.7, 'Health Outcomes', fontsize=14, fontweight='bold', ha='center', color=color_health)
ax.text(4.75, 4.3, '• All-cause mortality', fontsize=9, ha='center')
ax.text(4.75, 4.0, '• Cause-specific mortality', fontsize=9, ha='center')
ax.text(4.75, 3.7, '• Hospital admissions', fontsize=9, ha='center')
ax.text(4.75, 3.4, '• Emergency visits', fontsize=9, ha='center')
ax.text(4.75, 3.1, '• Age/sex stratification', fontsize=9, ha='center')

# ===== ATTRIBUTION RESULTS =====
result_box = FancyBboxPatch((6.8, 3), 2.5, 2,
                            boxstyle="round,pad=0.1",
                            edgecolor='#8c564b', facecolor='#8c564b', alpha=0.2, linewidth=2)
ax.add_patch(result_box)
ax.text(8.05, 4.7, 'Attribution Results', fontsize=14, fontweight='bold', ha='center', color='#8c564b')
ax.text(8.05, 4.3, '• Attributable deaths', fontsize=9, ha='center')
ax.text(8.05, 4.0, '• Attributable fraction', fontsize=9, ha='center')
ax.text(8.05, 3.7, '• Relative risk', fontsize=9, ha='center')
ax.text(8.05, 3.4, '• Uncertainty bounds', fontsize=9, ha='center')
ax.text(8.05, 3.1, '• Temporal trends', fontsize=9, ha='center')

# ===== ARROWS SHOWING WORKFLOW =====
# Climate to Exposure
arrow1 = FancyArrowPatch((2.3, 7.5), (3.5, 7.25),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow1)

# Counterfactual to Exposure
arrow2 = FancyArrowPatch((2.3, 5.75), (3.5, 6.75),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black', linestyle='--')
ax.add_patch(arrow2)

# Exposure to Epi Models
arrow3 = FancyArrowPatch((6.0, 7.25), (6.8, 7.25),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow3)

# Exposure to Health
arrow4 = FancyArrowPatch((4.75, 6.0), (4.75, 5.0),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow4)

# Health to Results
arrow5 = FancyArrowPatch((6.0, 4.0), (6.8, 4.0),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow5)

# Epi Models to Results
arrow6 = FancyArrowPatch((8.05, 6.0), (8.05, 5.0),
                         arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow6)

# ===== KEY CONCEPTS BOX =====
concept_box = FancyBboxPatch((0.3, 0.5), 4, 2,
                             boxstyle="round,pad=0.1",
                             edgecolor='gray', facecolor=color_light, alpha=0.5, linewidth=1.5)
ax.add_patch(concept_box)
ax.text(2.3, 2.2, 'Key Concepts', fontsize=12, fontweight='bold', ha='center')
ax.text(0.5, 1.85, '• Attribution: Comparing observed (factual) climate with', fontsize=8.5, ha='left')
ax.text(0.7, 1.6, 'counterfactual (no anthropogenic forcing) scenarios', fontsize=8.5, ha='left')
ax.text(0.5, 1.3, '• DLNM: Models non-linear and delayed temperature effects', fontsize=8.5, ha='left')
ax.text(0.5, 1.0, '• Attributable fraction: Proportion of health burden due to', fontsize=8.5, ha='left')
ax.text(0.7, 0.75, 'human-caused climate change', fontsize=8.5, ha='left')

# ===== UNCERTAINTY BOX =====
uncertainty_box = FancyBboxPatch((5.2, 0.5), 4, 2,
                                 boxstyle="round,pad=0.1",
                                 edgecolor='gray', facecolor=color_light, alpha=0.5, linewidth=1.5)
ax.add_patch(uncertainty_box)
ax.text(7.2, 2.2, 'Sources of Uncertainty', fontsize=12, fontweight='bold', ha='center')
ax.text(5.4, 1.85, '• Climate model uncertainty', fontsize=8.5, ha='left')
ax.text(5.4, 1.6, '• Exposure-response function shape', fontsize=8.5, ha='left')
ax.text(5.4, 1.35, '• Population vulnerability changes', fontsize=8.5, ha='left')
ax.text(5.4, 1.1, '• Counterfactual definition', fontsize=8.5, ha='left')
ax.text(5.4, 0.85, '• Health data quality and completeness', fontsize=8.5, ha='left')

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "01_conceptual_framework.svg", format='svg', bbox_inches='tight', dpi=300)
plt.savefig(OUTPUT_DIR / "01_conceptual_framework.png", format='png', bbox_inches='tight', dpi=300)
print("Conceptual framework diagram saved!")
plt.show()
