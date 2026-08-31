"""
ML-Enhanced Heat Health Attribution Framework
==============================================

This diagram illustrates how machine learning methods integrate at each stage
of the heat-health attribution pipeline, from climate modeling through prediction.

Key ML Integration Points:
- Climate downscaling and counterfactual generation (GANs, CNNs)
- Exposure prediction (ConvLSTM, Spatial-temporal models)
- Epidemiological modeling (Neural networks, XGBoost)
- Vulnerability mapping (Random Forest, SHAP)
- Early warning systems (Ensemble ML methods)

Based on latest research (2024-2025) combining traditional epidemiology with
deep learning and explainable AI approaches.

Author: Climate-Health Attribution Team
Date: October 2025
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
import numpy as np
from pathlib import Path

# Figures are written relative to this script, not to an absolute local path.
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"

def create_ml_enhanced_framework():
    """
    Create comprehensive ML-enhanced attribution framework diagram
    optimized for Figma editing with proper spacing and hierarchy.
    """

    # Set up figure with optimal spacing
    fig, ax = plt.subplots(figsize=(18, 14), dpi=300)
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 14)
    ax.axis('off')

    # Professional color palette (colorblind-safe)
    colors = {
        'climate': '#0173B2',      # Blue - Climate data
        'ml': '#DE8F05',           # Orange - ML methods
        'exposure': '#029E73',     # Teal - Exposure assessment
        'health': '#CC78BC',       # Purple - Health outcomes
        'traditional': '#CA9161',  # Tan - Traditional methods
        'results': '#949494',      # Gray - Results
        'bg_light': '#F5F5F5',     # Light background
        'text_dark': '#2D2D2D',    # Dark text
        'accent': '#ECE133'        # Yellow accent
    }

    # ============ TITLE AND SUBTITLE ============
    ax.text(9, 13.3, 'ML-Enhanced Heat Health Attribution Framework',
            fontsize=22, fontweight='bold', ha='center', va='top',
            color=colors['text_dark'])
    ax.text(9, 12.8, 'Integration of Machine Learning at Each Stage of the Attribution Pipeline',
            fontsize=13, ha='center', va='top', style='italic',
            color=colors['text_dark'], alpha=0.8)

    # ============ STAGE 1: CLIMATE DATA & MODELING ============
    stage1_y = 10.5

    # Traditional approach
    trad_climate = FancyBboxPatch((0.5, stage1_y), 3.5, 1.8,
                                  boxstyle="round,pad=0.12",
                                  edgecolor=colors['traditional'],
                                  facecolor=colors['traditional'],
                                  alpha=0.15, linewidth=2.5)
    ax.add_patch(trad_climate)
    ax.text(2.25, stage1_y + 1.5, 'Traditional Climate Data',
            fontsize=11, fontweight='bold', ha='center', color=colors['traditional'])
    ax.text(2.25, stage1_y + 1.1, '• Climate models (GCMs)', fontsize=9, ha='center')
    ax.text(2.25, stage1_y + 0.8, '• Reanalysis (ERA5)', fontsize=9, ha='center')
    ax.text(2.25, stage1_y + 0.5, '• Statistical downscaling', fontsize=9, ha='center')
    ax.text(2.25, stage1_y + 0.2, '• Simple bias correction', fontsize=9, ha='center')

    # ML enhancement
    ml_climate = FancyBboxPatch((4.5, stage1_y), 3.5, 1.8,
                                boxstyle="round,pad=0.12",
                                edgecolor=colors['ml'],
                                facecolor=colors['ml'],
                                alpha=0.2, linewidth=2.5)
    ax.add_patch(ml_climate)
    ax.text(6.25, stage1_y + 1.5, 'ML-Enhanced Climate',
            fontsize=11, fontweight='bold', ha='center', color=colors['ml'])
    ax.text(6.25, stage1_y + 1.1, '• CNN-based downscaling', fontsize=9, ha='center')
    ax.text(6.25, stage1_y + 0.8, '• GAN counterfactuals', fontsize=9, ha='center')
    ax.text(6.25, stage1_y + 0.5, '• Transfer learning', fontsize=9, ha='center')
    ax.text(6.25, stage1_y + 0.2, '• Ensemble predictions', fontsize=9, ha='center')

    # ML badge
    ml_badge1 = Circle((7.6, stage1_y + 1.65), 0.25,
                       facecolor=colors['ml'], edgecolor='white', linewidth=2, zorder=10)
    ax.add_patch(ml_badge1)
    ax.text(7.6, stage1_y + 1.65, 'ML', fontsize=8, fontweight='bold',
            ha='center', va='center', color='white', zorder=11)

    # ============ STAGE 2: EXPOSURE ASSESSMENT ============
    stage2_y = 7.8

    # Traditional approach
    trad_exposure = FancyBboxPatch((0.5, stage2_y), 3.5, 1.8,
                                   boxstyle="round,pad=0.12",
                                   edgecolor=colors['traditional'],
                                   facecolor=colors['traditional'],
                                   alpha=0.15, linewidth=2.5)
    ax.add_patch(trad_exposure)
    ax.text(2.25, stage2_y + 1.5, 'Traditional Exposure',
            fontsize=11, fontweight='bold', ha='center', color=colors['traditional'])
    ax.text(2.25, stage2_y + 1.1, '• Simple heat metrics', fontsize=9, ha='center')
    ax.text(2.25, stage2_y + 0.8, '• Fixed thresholds', fontsize=9, ha='center')
    ax.text(2.25, stage2_y + 0.5, '• Population averages', fontsize=9, ha='center')
    ax.text(2.25, stage2_y + 0.2, '• Coarse spatial resolution', fontsize=9, ha='center')

    # ML enhancement
    ml_exposure = FancyBboxPatch((4.5, stage2_y), 3.5, 1.8,
                                 boxstyle="round,pad=0.12",
                                 edgecolor=colors['ml'],
                                 facecolor=colors['ml'],
                                 alpha=0.2, linewidth=2.5)
    ax.add_patch(ml_exposure)
    ax.text(6.25, stage2_y + 1.5, 'ML-Enhanced Exposure',
            fontsize=11, fontweight='bold', ha='center', color=colors['ml'])
    ax.text(6.25, stage2_y + 1.1, '• ConvLSTM spatial-temporal', fontsize=9, ha='center')
    ax.text(6.25, stage2_y + 0.8, '• Satellite + ground fusion', fontsize=9, ha='center')
    ax.text(6.25, stage2_y + 0.5, '• Individual-level prediction', fontsize=9, ha='center')
    ax.text(6.25, stage2_y + 0.2, '• Adaptive thresholds', fontsize=9, ha='center')

    # ML badge
    ml_badge2 = Circle((7.6, stage2_y + 1.65), 0.25,
                       facecolor=colors['ml'], edgecolor='white', linewidth=2, zorder=10)
    ax.add_patch(ml_badge2)
    ax.text(7.6, stage2_y + 1.65, 'ML', fontsize=8, fontweight='bold',
            ha='center', va='center', color='white', zorder=11)

    # ============ STAGE 3: EPIDEMIOLOGICAL MODELING ============
    stage3_y = 5.1

    # Traditional approach
    trad_epi = FancyBboxPatch((0.5, stage3_y), 3.5, 1.8,
                              boxstyle="round,pad=0.12",
                              edgecolor=colors['traditional'],
                              facecolor=colors['traditional'],
                              alpha=0.15, linewidth=2.5)
    ax.add_patch(trad_epi)
    ax.text(2.25, stage3_y + 1.5, 'Traditional DLNM',
            fontsize=11, fontweight='bold', ha='center', color=colors['traditional'])
    ax.text(2.25, stage3_y + 1.1, '• Natural splines', fontsize=9, ha='center')
    ax.text(2.25, stage3_y + 0.8, '• Poisson regression', fontsize=9, ha='center')
    ax.text(2.25, stage3_y + 0.5, '• Linear assumptions', fontsize=9, ha='center')
    ax.text(2.25, stage3_y + 0.2, '• Limited interactions', fontsize=9, ha='center')

    # ML enhancement
    ml_epi = FancyBboxPatch((4.5, stage3_y), 3.5, 1.8,
                            boxstyle="round,pad=0.12",
                            edgecolor=colors['ml'],
                            facecolor=colors['ml'],
                            alpha=0.2, linewidth=2.5)
    ax.add_patch(ml_epi)
    ax.text(6.25, stage3_y + 1.5, 'ML-Enhanced Modeling',
            fontsize=11, fontweight='bold', ha='center', color=colors['ml'])
    ax.text(6.25, stage3_y + 1.1, '• Neural networks (LSTM)', fontsize=9, ha='center')
    ax.text(6.25, stage3_y + 0.8, '• XGBoost + SHAP', fontsize=9, ha='center')
    ax.text(6.25, stage3_y + 0.5, '• Complex non-linearities', fontsize=9, ha='center')
    ax.text(6.25, stage3_y + 0.2, '• Automatic interactions', fontsize=9, ha='center')

    # ML badge
    ml_badge3 = Circle((7.6, stage3_y + 1.65), 0.25,
                       facecolor=colors['ml'], edgecolor='white', linewidth=2, zorder=10)
    ax.add_patch(ml_badge3)
    ax.text(7.6, stage3_y + 1.65, 'ML', fontsize=8, fontweight='bold',
            ha='center', va='center', color='white', zorder=11)

    # ============ STAGE 4: VULNERABILITY & PREDICTION ============
    stage4_y = 2.4

    # Traditional approach
    trad_vuln = FancyBboxPatch((0.5, stage4_y), 3.5, 1.8,
                               boxstyle="round,pad=0.12",
                               edgecolor=colors['traditional'],
                               facecolor=colors['traditional'],
                               alpha=0.15, linewidth=2.5)
    ax.add_patch(trad_vuln)
    ax.text(2.25, stage4_y + 1.5, 'Traditional Analysis',
            fontsize=11, fontweight='bold', ha='center', color=colors['traditional'])
    ax.text(2.25, stage4_y + 1.1, '• Stratified analysis', fontsize=9, ha='center')
    ax.text(2.25, stage4_y + 0.8, '• Pre-defined groups', fontsize=9, ha='center')
    ax.text(2.25, stage4_y + 0.5, '• Retrospective only', fontsize=9, ha='center')
    ax.text(2.25, stage4_y + 0.2, '• Limited predictive power', fontsize=9, ha='center')

    # ML enhancement
    ml_vuln = FancyBboxPatch((4.5, stage4_y), 3.5, 1.8,
                             boxstyle="round,pad=0.12",
                             edgecolor=colors['ml'],
                             facecolor=colors['ml'],
                             alpha=0.2, linewidth=2.5)
    ax.add_patch(ml_vuln)
    ax.text(6.25, stage4_y + 1.5, 'ML-Enhanced Prediction',
            fontsize=11, fontweight='bold', ha='center', color=colors['ml'])
    ax.text(6.25, stage4_y + 1.1, '• Random Forest mapping', fontsize=9, ha='center')
    ax.text(6.25, stage4_y + 0.8, '• Explainable AI (SHAP)', fontsize=9, ha='center')
    ax.text(6.25, stage4_y + 0.5, '• Real-time early warning', fontsize=9, ha='center')
    ax.text(6.25, stage4_y + 0.2, '• Ensemble forecasting', fontsize=9, ha='center')

    # ML badge
    ml_badge4 = Circle((7.6, stage4_y + 1.65), 0.25,
                       facecolor=colors['ml'], edgecolor='white', linewidth=2, zorder=10)
    ax.add_patch(ml_badge4)
    ax.text(7.6, stage4_y + 1.65, 'ML', fontsize=8, fontweight='bold',
            ha='center', va='center', color='white', zorder=11)

    # ============ RIGHT PANEL: KEY ADVANTAGES ============

    # Advantages box
    adv_box = FancyBboxPatch((9.5, 2.4), 8, 9.6,
                             boxstyle="round,pad=0.15",
                             edgecolor=colors['ml'],
                             facecolor=colors['bg_light'],
                             alpha=0.3, linewidth=2.5)
    ax.add_patch(adv_box)

    ax.text(13.5, 11.5, 'ML Integration Advantages',
            fontsize=14, fontweight='bold', ha='center', color=colors['ml'])

    # Section 1: Performance
    ax.text(9.8, 10.8, '1. Enhanced Performance',
            fontsize=11, fontweight='bold', ha='left', color=colors['text_dark'])
    ax.text(10.0, 10.4, '• Captures complex non-linear relationships', fontsize=9, ha='left')
    ax.text(10.0, 10.1, '• Automatic feature interaction detection', fontsize=9, ha='left')
    ax.text(10.0, 9.8, '• Higher predictive accuracy', fontsize=9, ha='left')
    ax.text(10.0, 9.5, '• Better uncertainty quantification', fontsize=9, ha='left')

    # Section 2: Spatial-Temporal
    ax.text(9.8, 9.0, '2. Spatial-Temporal Modeling',
            fontsize=11, fontweight='bold', ha='left', color=colors['text_dark'])
    ax.text(10.0, 8.6, '• ConvLSTM for spatial dependencies', fontsize=9, ha='left')
    ax.text(10.0, 8.3, '• Attention mechanisms for lag effects', fontsize=9, ha='left')
    ax.text(10.0, 8.0, '• Multi-scale processing', fontsize=9, ha='left')
    ax.text(10.0, 7.7, '• Transfer learning across cities', fontsize=9, ha='left')

    # Section 3: Interpretability
    ax.text(9.8, 7.2, '3. Explainable AI',
            fontsize=11, fontweight='bold', ha='left', color=colors['text_dark'])
    ax.text(10.0, 6.8, '• SHAP values for feature importance', fontsize=9, ha='left')
    ax.text(10.0, 6.5, '• Attention maps show temporal focus', fontsize=9, ha='left')
    ax.text(10.0, 6.2, '• Partial dependence plots', fontsize=9, ha='left')
    ax.text(10.0, 5.9, '• Individual prediction explanations', fontsize=9, ha='left')

    # Section 4: Real-time Applications
    ax.text(9.8, 5.4, '4. Operational Systems',
            fontsize=11, fontweight='bold', ha='left', color=colors['text_dark'])
    ax.text(10.0, 5.0, '• Real-time early warning systems', fontsize=9, ha='left')
    ax.text(10.0, 4.7, '• Ensemble forecasting (7-14 days)', fontsize=9, ha='left')
    ax.text(10.0, 4.4, '• Adaptive learning from new data', fontsize=9, ha='left')
    ax.text(10.0, 4.1, '• Mobile/edge deployment capability', fontsize=9, ha='left')

    # Section 5: Key Methods
    ax.text(9.8, 3.6, '5. Core ML Methods',
            fontsize=11, fontweight='bold', ha='left', color=colors['text_dark'])
    ax.text(10.0, 3.2, '• Deep Learning: CNN, LSTM, Transformers', fontsize=9, ha='left')
    ax.text(10.0, 2.9, '• Ensemble: XGBoost, Random Forest', fontsize=9, ha='left')
    ax.text(10.0, 2.6, '• Generative: GANs for counterfactuals', fontsize=9, ha='left')

    # ============ ARROWS SHOWING WORKFLOW ============
    arrow_props = dict(arrowstyle='->', mutation_scale=25, linewidth=2.5,
                      color=colors['text_dark'], alpha=0.7)

    # Vertical arrows on left (traditional path)
    ax.annotate('', xy=(2.25, stage2_y + 1.8), xytext=(2.25, stage1_y),
                arrowprops=arrow_props)
    ax.annotate('', xy=(2.25, stage3_y + 1.8), xytext=(2.25, stage2_y),
                arrowprops=arrow_props)
    ax.annotate('', xy=(2.25, stage4_y + 1.8), xytext=(2.25, stage3_y),
                arrowprops=arrow_props)

    # Vertical arrows on right (ML path)
    ax.annotate('', xy=(6.25, stage2_y + 1.8), xytext=(6.25, stage1_y),
                arrowprops=arrow_props)
    ax.annotate('', xy=(6.25, stage3_y + 1.8), xytext=(6.25, stage2_y),
                arrowprops=arrow_props)
    ax.annotate('', xy=(6.25, stage4_y + 1.8), xytext=(6.25, stage3_y),
                arrowprops=arrow_props)

    # ============ LEGEND ============
    legend_y = 0.8
    ax.text(9, legend_y + 0.5, 'Framework Components',
            fontsize=11, fontweight='bold', ha='center', color=colors['text_dark'])

    # Legend items
    leg_items = [
        (colors['traditional'], 'Traditional Methods'),
        (colors['ml'], 'ML-Enhanced Methods'),
    ]

    x_start = 6.5
    for i, (color, label) in enumerate(leg_items):
        rect = Rectangle((x_start + i*3.5, legend_y), 0.3, 0.2,
                        facecolor=color, edgecolor=color, alpha=0.5)
        ax.add_patch(rect)
        ax.text(x_start + i*3.5 + 0.5, legend_y + 0.1, label,
               fontsize=9, va='center', ha='left')

    # ============ FOOTER ============
    ax.text(9, 0.3,
            'Based on latest research (2024-2025) | Optimized for Figma editing',
            fontsize=8, ha='center', style='italic', color=colors['text_dark'], alpha=0.6)

    plt.tight_layout()
    return fig, ax


if __name__ == "__main__":
    fig, ax = create_ml_enhanced_framework()

    # Save as SVG (optimized for Figma)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_svg = OUTPUT_DIR / "ml_01_enhanced_framework.svg"
    plt.savefig(output_svg, format='svg', bbox_inches='tight', dpi=300)

    # Save as PNG for preview
    output_png = OUTPUT_DIR / "ml_01_enhanced_framework.png"
    plt.savefig(output_png, format='png', bbox_inches='tight', dpi=300)

    print(f"ML-Enhanced Framework diagram saved!")
    print(f"SVG: {output_svg}")
    print(f"PNG: {output_png}")
    plt.show()
