"""
ML vs Traditional Methods Comparison
=====================================

Side-by-side comparison showing advantages of hybrid ML-epidemiological approaches
for heat-health attribution. Visualizes performance metrics, interpretability,
and computational considerations.

Key Comparisons:
- DLNM vs Neural Network exposure-response
- Traditional regression vs XGBoost/Random Forest
- Manual feature engineering vs deep learning
- Static vs adaptive models

Author: Climate-Health Attribution Team
Date: October 2025
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Wedge
import numpy as np
from pathlib import Path

# Figures are written relative to this script, not to an absolute local path.
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"

def create_methods_comparison():
    """
    Create comprehensive methods comparison diagram with
    optimal spacing and visual hierarchy.
    """

    # Set up figure
    fig, ax = plt.subplots(figsize=(18, 12), dpi=300)
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 12)
    ax.axis('off')

    # Professional color palette
    colors = {
        'traditional': '#7570B3',   # Purple - Traditional
        'ml': '#D95F02',            # Orange - ML
        'hybrid': '#1B9E77',        # Teal - Hybrid
        'bg_light': '#F7F7F7',
        'text_dark': '#2D2D2D',
        'accent_good': '#66C2A5',   # Green - advantages
        'accent_warn': '#FC8D62',   # Orange - limitations
    }

    # ============ TITLE ============
    ax.text(9, 11.5, 'Traditional vs ML vs Hybrid Approaches',
            fontsize=22, fontweight='bold', ha='center', color=colors['text_dark'])
    ax.text(9, 11.0, 'Comparative Analysis for Heat-Health Attribution',
            fontsize=13, ha='center', style='italic', color=colors['text_dark'], alpha=0.8)

    # ============ COLUMN HEADERS ============
    col_y = 10.3
    col_widths = 5.2
    col_spacing = 0.2

    # Traditional column
    trad_x = 0.5
    ax.text(trad_x + col_widths/2, col_y, 'Traditional DLNM',
            fontsize=14, fontweight='bold', ha='center', color=colors['traditional'])

    # ML column
    ml_x = trad_x + col_widths + col_spacing
    ax.text(ml_x + col_widths/2, col_y, 'Pure ML Methods',
            fontsize=14, fontweight='bold', ha='center', color=colors['ml'])

    # Hybrid column
    hybrid_x = ml_x + col_widths + col_spacing
    ax.text(hybrid_x + col_widths/2, col_y, 'Hybrid DLNM-ML',
            fontsize=14, fontweight='bold', ha='center', color=colors['hybrid'])

    # ============ ROW 1: METHODOLOGY ============
    row1_y = 8.2
    row_height = 1.6

    # Traditional
    trad_method = FancyBboxPatch((trad_x, row1_y), col_widths, row_height,
                                 boxstyle="round,pad=0.1",
                                 edgecolor=colors['traditional'],
                                 facecolor=colors['traditional'],
                                 alpha=0.15, linewidth=2)
    ax.add_patch(trad_method)
    ax.text(trad_x + col_widths/2, row1_y + 1.35, 'Methodology',
            fontsize=10, fontweight='bold', ha='center', color=colors['traditional'])
    ax.text(trad_x + 0.2, row1_y + 1.0, '• Distributed lag non-linear models', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row1_y + 0.75, '• Natural/B-splines', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row1_y + 0.5, '• Generalized additive models', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row1_y + 0.25, '• Poisson/quasi-Poisson regression', fontsize=8, ha='left')

    # ML
    ml_method = FancyBboxPatch((ml_x, row1_y), col_widths, row_height,
                               boxstyle="round,pad=0.1",
                               edgecolor=colors['ml'],
                               facecolor=colors['ml'],
                               alpha=0.15, linewidth=2)
    ax.add_patch(ml_method)
    ax.text(ml_x + col_widths/2, row1_y + 1.35, 'Methodology',
            fontsize=10, fontweight='bold', ha='center', color=colors['ml'])
    ax.text(ml_x + 0.2, row1_y + 1.0, '• Neural networks (ANN, CNN, LSTM)', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row1_y + 0.75, '• XGBoost / Random Forest', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row1_y + 0.5, '• Attention mechanisms', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row1_y + 0.25, '• Deep ensemble methods', fontsize=8, ha='left')

    # Hybrid
    hybrid_method = FancyBboxPatch((hybrid_x, row1_y), col_widths, row_height,
                                   boxstyle="round,pad=0.1",
                                   edgecolor=colors['hybrid'],
                                   facecolor=colors['hybrid'],
                                   alpha=0.15, linewidth=2)
    ax.add_patch(hybrid_method)
    ax.text(hybrid_x + col_widths/2, row1_y + 1.35, 'Methodology',
            fontsize=10, fontweight='bold', ha='center', color=colors['hybrid'])
    ax.text(hybrid_x + 0.2, row1_y + 1.0, '• DLNM for exposure-response', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row1_y + 0.75, '• ML for feature selection/weighting', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row1_y + 0.5, '• Neural networks for confounders', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row1_y + 0.25, '• XAI for interpretability', fontsize=8, ha='left')

    # ============ ROW 2: ADVANTAGES ============
    row2_y = 6.0
    row2_height = 1.6

    # Traditional advantages
    trad_adv = FancyBboxPatch((trad_x, row2_y), col_widths, row2_height,
                              boxstyle="round,pad=0.1",
                              edgecolor=colors['accent_good'],
                              facecolor=colors['accent_good'],
                              alpha=0.1, linewidth=2)
    ax.add_patch(trad_adv)
    ax.text(trad_x + col_widths/2, row2_y + 1.35, 'Advantages',
            fontsize=10, fontweight='bold', ha='center', color=colors['accent_good'])
    ax.text(trad_x + 0.2, row2_y + 1.0, '✓ Well-established methodology', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row2_y + 0.75, '✓ Interpretable parameters', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row2_y + 0.5, '✓ Uncertainty quantification', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row2_y + 0.25, '✓ Publication acceptance', fontsize=8, ha='left')

    # ML advantages
    ml_adv = FancyBboxPatch((ml_x, row2_y), col_widths, row2_height,
                            boxstyle="round,pad=0.1",
                            edgecolor=colors['accent_good'],
                            facecolor=colors['accent_good'],
                            alpha=0.1, linewidth=2)
    ax.add_patch(ml_adv)
    ax.text(ml_x + col_widths/2, row2_y + 1.35, 'Advantages',
            fontsize=10, fontweight='bold', ha='center', color=colors['accent_good'])
    ax.text(ml_x + 0.2, row2_y + 1.0, '✓ Complex non-linearities', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row2_y + 0.75, '✓ Automatic feature engineering', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row2_y + 0.5, '✓ High predictive accuracy', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row2_y + 0.25, '✓ Handles big data efficiently', fontsize=8, ha='left')

    # Hybrid advantages
    hybrid_adv = FancyBboxPatch((hybrid_x, row2_y), col_widths, row2_height,
                                boxstyle="round,pad=0.1",
                                edgecolor=colors['accent_good'],
                                facecolor=colors['accent_good'],
                                alpha=0.1, linewidth=2)
    ax.add_patch(hybrid_adv)
    ax.text(hybrid_x + col_widths/2, row2_y + 1.35, 'Advantages',
            fontsize=10, fontweight='bold', ha='center', color=colors['accent_good'])
    ax.text(hybrid_x + 0.2, row2_y + 1.0, '✓ Best of both approaches', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row2_y + 0.75, '✓ Scientifically grounded + flexible', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row2_y + 0.5, '✓ Explainable predictions', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row2_y + 0.25, '✓ Robust uncertainty estimates', fontsize=8, ha='left')

    # ============ ROW 3: LIMITATIONS ============
    row3_y = 3.8
    row3_height = 1.6

    # Traditional limitations
    trad_lim = FancyBboxPatch((trad_x, row3_y), col_widths, row3_height,
                              boxstyle="round,pad=0.1",
                              edgecolor=colors['accent_warn'],
                              facecolor=colors['accent_warn'],
                              alpha=0.1, linewidth=2)
    ax.add_patch(trad_lim)
    ax.text(trad_x + col_widths/2, row3_y + 1.35, 'Limitations',
            fontsize=10, fontweight='bold', ha='center', color=colors['accent_warn'])
    ax.text(trad_x + 0.2, row3_y + 1.0, '⚠ Limited non-linear capacity', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row3_y + 0.75, '⚠ Manual model specification', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row3_y + 0.5, '⚠ Assumes parametric forms', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row3_y + 0.25, '⚠ Computational intensive (large data)', fontsize=8, ha='left')

    # ML limitations
    ml_lim = FancyBboxPatch((ml_x, row3_y), col_widths, row3_height,
                            boxstyle="round,pad=0.1",
                            edgecolor=colors['accent_warn'],
                            facecolor=colors['accent_warn'],
                            alpha=0.1, linewidth=2)
    ax.add_patch(ml_lim)
    ax.text(ml_x + col_widths/2, row3_y + 1.35, 'Limitations',
            fontsize=10, fontweight='bold', ha='center', color=colors['accent_warn'])
    ax.text(ml_x + 0.2, row3_y + 1.0, '⚠ "Black box" interpretability', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row3_y + 0.75, '⚠ Requires large datasets', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row3_y + 0.5, '⚠ Overfitting risks', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row3_y + 0.25, '⚠ Less accepted in epidemiology', fontsize=8, ha='left')

    # Hybrid limitations
    hybrid_lim = FancyBboxPatch((hybrid_x, row3_y), col_widths, row3_height,
                                boxstyle="round,pad=0.1",
                                edgecolor=colors['accent_warn'],
                                facecolor=colors['accent_warn'],
                                alpha=0.1, linewidth=2)
    ax.add_patch(hybrid_lim)
    ax.text(hybrid_x + col_widths/2, row3_y + 1.35, 'Limitations',
            fontsize=10, fontweight='bold', ha='center', color=colors['accent_warn'])
    ax.text(hybrid_x + 0.2, row3_y + 1.0, '⚠ More complex implementation', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row3_y + 0.75, '⚠ Requires expertise in both areas', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row3_y + 0.5, '⚠ Limited existing frameworks', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row3_y + 0.25, '⚠ Validation complexity', fontsize=8, ha='left')

    # ============ ROW 4: USE CASES ============
    row4_y = 1.6
    row4_height = 1.6

    # Traditional use cases
    trad_use = FancyBboxPatch((trad_x, row4_y), col_widths, row4_height,
                              boxstyle="round,pad=0.1",
                              edgecolor=colors['traditional'],
                              facecolor=colors['bg_light'],
                              alpha=0.5, linewidth=2)
    ax.add_patch(trad_use)
    ax.text(trad_x + col_widths/2, row4_y + 1.35, 'Best Use Cases',
            fontsize=10, fontweight='bold', ha='center', color=colors['traditional'])
    ax.text(trad_x + 0.2, row4_y + 1.0, '→ Traditional epidemiology studies', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row4_y + 0.75, '→ Small to medium datasets', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row4_y + 0.5, '→ Regulatory/policy reporting', fontsize=8, ha='left')
    ax.text(trad_x + 0.2, row4_y + 0.25, '→ When interpretability is critical', fontsize=8, ha='left')

    # ML use cases
    ml_use = FancyBboxPatch((ml_x, row4_y), col_widths, row4_height,
                            boxstyle="round,pad=0.1",
                            edgecolor=colors['ml'],
                            facecolor=colors['bg_light'],
                            alpha=0.5, linewidth=2)
    ax.add_patch(ml_use)
    ax.text(ml_x + col_widths/2, row4_y + 1.35, 'Best Use Cases',
            fontsize=10, fontweight='bold', ha='center', color=colors['ml'])
    ax.text(ml_x + 0.2, row4_y + 1.0, '→ Early warning systems', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row4_y + 0.75, '→ Large spatiotemporal datasets', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row4_y + 0.5, '→ Real-time prediction', fontsize=8, ha='left')
    ax.text(ml_x + 0.2, row4_y + 0.25, '→ Exploratory analysis', fontsize=8, ha='left')

    # Hybrid use cases
    hybrid_use = FancyBboxPatch((hybrid_x, row4_y), col_widths, row4_height,
                                boxstyle="round,pad=0.1",
                                edgecolor=colors['hybrid'],
                                facecolor=colors['bg_light'],
                                alpha=0.5, linewidth=2)
    ax.add_patch(hybrid_use)
    ax.text(hybrid_x + col_widths/2, row4_y + 1.35, 'Best Use Cases',
            fontsize=10, fontweight='bold', ha='center', color=colors['hybrid'])
    ax.text(hybrid_x + 0.2, row4_y + 1.0, '→ Comprehensive attribution studies', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row4_y + 0.75, '→ Publication + operational use', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row4_y + 0.5, '→ Complex vulnerability mapping', fontsize=8, ha='left')
    ax.text(hybrid_x + 0.2, row4_y + 0.25, '→ Next-gen health surveillance', fontsize=8, ha='left')

    # ============ RECOMMENDATION ARROW ============
    arrow_y = 0.6
    arrow_props = dict(arrowstyle='->', mutation_scale=30, linewidth=3,
                      color=colors['hybrid'], alpha=0.7)
    ax.annotate('', xy=(hybrid_x + col_widths/2, arrow_y + 0.5),
                xytext=(trad_x, arrow_y + 0.5),
                arrowprops=arrow_props)

    ax.text(9, arrow_y + 0.5, 'Recommended Future Direction',
            fontsize=11, fontweight='bold', ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white',
                     edgecolor=colors['hybrid'], linewidth=2))

    # ============ FOOTER ============
    ax.text(9, 0.2,
            'Based on comparative studies (2024-2025) | Hybrid approaches offer optimal balance',
            fontsize=8, ha='center', style='italic', color=colors['text_dark'], alpha=0.6)

    plt.tight_layout()
    return fig, ax


if __name__ == "__main__":
    fig, ax = create_methods_comparison()

    # Save outputs
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_svg = OUTPUT_DIR / "ml_02_methods_comparison.svg"
    plt.savefig(output_svg, format='svg', bbox_inches='tight', dpi=300)

    output_png = OUTPUT_DIR / "ml_02_methods_comparison.png"
    plt.savefig(output_png, format='png', bbox_inches='tight', dpi=300)

    print(f"Methods Comparison diagram saved!")
    print(f"SVG: {output_svg}")
    print(f"PNG: {output_png}")
    plt.show()
