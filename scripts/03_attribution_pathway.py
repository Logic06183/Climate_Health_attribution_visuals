"""
Attribution Pathway Diagram
Shows the causal pathway from anthropogenic forcing to health outcomes
with counterfactual comparison
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np
from pathlib import Path

# Figures are written relative to this script, so the working directory does not matter.
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Set up figure
fig, ax = plt.subplots(figsize=(16, 11), dpi=300)
ax.set_xlim(0, 16)
ax.set_ylim(0, 11)
ax.axis('off')

# Colors
color_factual = '#d62728'  # Red for factual
color_counter = '#1f77b4'  # Blue for counterfactual
color_attribution = '#2ca02c'  # Green for attribution result
color_bg = '#f9f9f9'

# Add background
bg_rect = mpatches.Rectangle((0, 0), 16, 11, facecolor=color_bg, alpha=0.3, zorder=0)
ax.add_patch(bg_rect)

# Title
ax.text(8, 10.5, 'Heat Health Attribution Pathway: Factual vs. Counterfactual',
        fontsize=22, fontweight='bold', ha='center', va='top')

# ===== FACTUAL PATHWAY (TOP) =====
ax.text(8, 9.7, 'FACTUAL WORLD (Observed)', fontsize=16, fontweight='bold',
        ha='center', color=color_factual,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor=color_factual, linewidth=2))

# Step 1: Anthropogenic Forcing (Factual)
forcing_box = FancyBboxPatch((0.5, 8), 2.5, 1.2,
                             boxstyle="round,pad=0.1",
                             edgecolor=color_factual, facecolor=color_factual,
                             alpha=0.2, linewidth=2.5)
ax.add_patch(forcing_box)
ax.text(1.75, 8.9, 'Anthropogenic', fontsize=12, fontweight='bold', ha='center', color=color_factual)
ax.text(1.75, 8.6, 'Forcing', fontsize=12, fontweight='bold', ha='center', color=color_factual)
ax.text(1.75, 8.3, '• GHG emissions', fontsize=9, ha='center')
ax.text(1.75, 8.05, '• Aerosols', fontsize=9, ha='center')

# Step 2: Climate Response (Factual)
climate_box = FancyBboxPatch((3.8, 8), 2.5, 1.2,
                             boxstyle="round,pad=0.1",
                             edgecolor=color_factual, facecolor=color_factual,
                             alpha=0.2, linewidth=2.5)
ax.add_patch(climate_box)
ax.text(5.05, 8.9, 'Climate', fontsize=12, fontweight='bold', ha='center', color=color_factual)
ax.text(5.05, 8.6, 'Response', fontsize=12, fontweight='bold', ha='center', color=color_factual)
ax.text(5.05, 8.3, '• +1.1°C warming', fontsize=9, ha='center')
ax.text(5.05, 8.05, '• Heat extremes ↑', fontsize=9, ha='center')

# Step 3: Population Exposure (Factual)
exposure_box = FancyBboxPatch((7.1, 8), 2.5, 1.2,
                              boxstyle="round,pad=0.1",
                              edgecolor=color_factual, facecolor=color_factual,
                              alpha=0.2, linewidth=2.5)
ax.add_patch(exposure_box)
ax.text(8.35, 8.9, 'Population', fontsize=12, fontweight='bold', ha='center', color=color_factual)
ax.text(8.35, 8.6, 'Exposure', fontsize=12, fontweight='bold', ha='center', color=color_factual)
ax.text(8.35, 8.3, '• Urban heat', fontsize=9, ha='center')
ax.text(8.35, 8.05, '• Vulnerable groups', fontsize=9, ha='center')

# Step 4: Health Impact (Factual)
health_box = FancyBboxPatch((10.4, 8), 2.5, 1.2,
                            boxstyle="round,pad=0.1",
                            edgecolor=color_factual, facecolor=color_factual,
                            alpha=0.2, linewidth=2.5)
ax.add_patch(health_box)
ax.text(11.65, 8.9, 'Health Impact', fontsize=12, fontweight='bold', ha='center', color=color_factual)
ax.text(11.65, 8.6, '(Observed)', fontsize=12, fontweight='bold', ha='center', color=color_factual)
ax.text(11.65, 8.3, '• Mortality: N₁', fontsize=9, ha='center')
ax.text(11.65, 8.05, '• Morbidity: M₁', fontsize=9, ha='center')

# Arrows for factual pathway
for start_x, end_x in [(3, 3.8), (6.3, 7.1), (9.6, 10.4)]:
    arrow = FancyArrowPatch((start_x, 8.6), (end_x, 8.6),
                           arrowstyle='->', mutation_scale=25,
                           linewidth=3, color=color_factual)
    ax.add_patch(arrow)

# ===== COUNTERFACTUAL PATHWAY (MIDDLE) =====
ax.text(8, 6.7, 'COUNTERFACTUAL WORLD (Modeled)', fontsize=16, fontweight='bold',
        ha='center', color=color_counter,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor=color_counter, linewidth=2))

# Step 1: Natural Variability Only
natural_box = FancyBboxPatch((0.5, 5), 2.5, 1.2,
                             boxstyle="round,pad=0.1",
                             edgecolor=color_counter, facecolor=color_counter,
                             alpha=0.15, linewidth=2.5, linestyle='--')
ax.add_patch(natural_box)
ax.text(1.75, 5.9, 'Natural Forcing', fontsize=12, fontweight='bold', ha='center', color=color_counter)
ax.text(1.75, 5.6, 'Only', fontsize=12, fontweight='bold', ha='center', color=color_counter)
ax.text(1.75, 5.3, '• Solar variations', fontsize=9, ha='center')
ax.text(1.75, 5.05, '• Volcanic activity', fontsize=9, ha='center')

# Step 2: Climate Response (Counter)
climate_counter_box = FancyBboxPatch((3.8, 5), 2.5, 1.2,
                                     boxstyle="round,pad=0.1",
                                     edgecolor=color_counter, facecolor=color_counter,
                                     alpha=0.15, linewidth=2.5, linestyle='--')
ax.add_patch(climate_counter_box)
ax.text(5.05, 5.9, 'Climate', fontsize=12, fontweight='bold', ha='center', color=color_counter)
ax.text(5.05, 5.6, 'Response', fontsize=12, fontweight='bold', ha='center', color=color_counter)
ax.text(5.05, 5.3, '• Pre-industrial', fontsize=9, ha='center')
ax.text(5.05, 5.05, '• Fewer extremes', fontsize=9, ha='center')

# Step 3: Population Exposure (Counter)
exposure_counter_box = FancyBboxPatch((7.1, 5), 2.5, 1.2,
                                      boxstyle="round,pad=0.1",
                                      edgecolor=color_counter, facecolor=color_counter,
                                      alpha=0.15, linewidth=2.5, linestyle='--')
ax.add_patch(exposure_counter_box)
ax.text(8.35, 5.9, 'Population', fontsize=12, fontweight='bold', ha='center', color=color_counter)
ax.text(8.35, 5.6, 'Exposure', fontsize=12, fontweight='bold', ha='center', color=color_counter)
ax.text(8.35, 5.3, '• Same population', fontsize=9, ha='center')
ax.text(8.35, 5.05, '• Lower heat exposure', fontsize=9, ha='center')

# Step 4: Health Impact (Counter)
health_counter_box = FancyBboxPatch((10.4, 5), 2.5, 1.2,
                                    boxstyle="round,pad=0.1",
                                    edgecolor=color_counter, facecolor=color_counter,
                                    alpha=0.15, linewidth=2.5, linestyle='--')
ax.add_patch(health_counter_box)
ax.text(11.65, 5.9, 'Health Impact', fontsize=12, fontweight='bold', ha='center', color=color_counter)
ax.text(11.65, 5.6, '(Expected)', fontsize=12, fontweight='bold', ha='center', color=color_counter)
ax.text(11.65, 5.3, '• Mortality: N₀', fontsize=9, ha='center')
ax.text(11.65, 5.05, '• Morbidity: M₀', fontsize=9, ha='center')

# Arrows for counterfactual pathway
for start_x, end_x in [(3, 3.8), (6.3, 7.1), (9.6, 10.4)]:
    arrow = FancyArrowPatch((start_x, 5.6), (end_x, 5.6),
                           arrowstyle='->', mutation_scale=25,
                           linewidth=3, color=color_counter, linestyle='--')
    ax.add_patch(arrow)

# ===== ATTRIBUTION CALCULATION (BOTTOM) =====
# Draw comparison arrows
comparison_arrow1 = FancyArrowPatch((11.65, 7.8), (11.65, 6.4),
                                   arrowstyle='<->', mutation_scale=30,
                                   linewidth=4, color=color_attribution)
ax.add_patch(comparison_arrow1)

ax.text(13, 7.1, 'COMPARE', fontsize=14, fontweight='bold', ha='left',
        color=color_attribution, rotation=-90, va='center')

# Attribution box
attribution_box = FancyBboxPatch((0.5, 1.2), 15, 3,
                                 boxstyle="round,pad=0.15",
                                 edgecolor=color_attribution, facecolor=color_attribution,
                                 alpha=0.1, linewidth=3)
ax.add_patch(attribution_box)

ax.text(8, 3.9, 'ATTRIBUTION METRICS', fontsize=16, fontweight='bold',
        ha='center', color=color_attribution)

# Three columns of attribution metrics
# Column 1: Attributable Number
col1_x = 2.5
ax.text(col1_x, 3.3, 'Attributable Deaths/Cases', fontsize=13, fontweight='bold', ha='center')
ax.text(col1_x, 2.9, 'AN = N₁ - N₀', fontsize=12, ha='center',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor=color_attribution, linewidth=2))
ax.text(col1_x, 2.4, '(Absolute difference)', fontsize=10, ha='center', style='italic')
ax.text(col1_x, 2.1, 'Deaths attributable to', fontsize=9, ha='center')
ax.text(col1_x, 1.85, 'anthropogenic climate change', fontsize=9, ha='center')

# Column 2: Attributable Fraction
col2_x = 8
ax.text(col2_x, 3.3, 'Attributable Fraction', fontsize=13, fontweight='bold', ha='center')
ax.text(col2_x, 2.9, 'AF = (N₁ - N₀) / N₁', fontsize=12, ha='center',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor=color_attribution, linewidth=2))
ax.text(col2_x, 2.4, '(Proportion of burden)', fontsize=10, ha='center', style='italic')
ax.text(col2_x, 2.1, 'Percentage of observed deaths', fontsize=9, ha='center')
ax.text(col2_x, 1.85, 'due to climate change', fontsize=9, ha='center')

# Column 3: Relative Risk
col3_x = 13.5
ax.text(col3_x, 3.3, 'Relative Risk', fontsize=13, fontweight='bold', ha='center')
ax.text(col3_x, 2.9, 'RR = N₁ / N₀', fontsize=12, ha='center',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor=color_attribution, linewidth=2))
ax.text(col3_x, 2.4, '(Relative increase)', fontsize=10, ha='center', style='italic')
ax.text(col3_x, 2.1, 'How many times higher', fontsize=9, ha='center')
ax.text(col3_x, 1.85, 'mortality is vs. counterfactual', fontsize=9, ha='center')

# Bottom note box
note_box = FancyBboxPatch((0.5, 0.1), 15, 0.9,
                         boxstyle="round,pad=0.1",
                         edgecolor='gray', facecolor='lightyellow', alpha=0.7, linewidth=1.5)
ax.add_patch(note_box)
ax.text(8, 0.75, 'Key Assumptions:', fontsize=11, fontweight='bold', ha='center')
ax.text(1, 0.45, '• Same population vulnerability in both scenarios', fontsize=9, ha='left')
ax.text(1, 0.23, '• Same exposure-response function applies', fontsize=9, ha='left')
ax.text(8.5, 0.45, '• Counterfactual derived from climate models (e.g., CMIP6)', fontsize=9, ha='left')
ax.text(8.5, 0.23, '• Epidemiological model (DLNM) captures temperature-mortality relationship', fontsize=9, ha='left')

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "03_attribution_pathway.svg", format='svg', bbox_inches='tight', dpi=300)
plt.savefig(OUTPUT_DIR / "03_attribution_pathway.png", format='png', bbox_inches='tight', dpi=300)
print("Attribution pathway diagram saved!")
plt.show()
