"""
Explainable AI Workflow for Heat-Health Attribution
====================================================

Demonstrates how XAI methods (SHAP, LIME, attention maps) provide interpretability
for ML-based heat-health attribution results. Shows the complete workflow from
model prediction through interpretation to actionable insights.

Key XAI Methods:
- SHAP (SHapley Additive exPlanations) for feature importance
- LIME (Local Interpretable Model-agnostic Explanations)
- Attention weight visualization
- Partial dependence plots
- Individual prediction explanations

Author: Climate-Health Attribution Team
Date: October 2025
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Wedge, Polygon
import numpy as np
from pathlib import Path

# Figures are written relative to this script, not to an absolute local path.
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"

def create_explainable_ai_workflow():
    """
    Create comprehensive XAI workflow diagram with
    optimal spacing and clear information hierarchy.
    """

    # Set up figure
    fig, ax = plt.subplots(figsize=(20, 12), dpi=300)
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 12)
    ax.axis('off')

    # Professional color palette
    colors = {
        'model': '#E15759',         # Red - ML Model
        'shap': '#4E79A7',          # Blue - SHAP
        'lime': '#59A14F',          # Green - LIME
        'attention': '#F28E2B',     # Orange - Attention
        'output': '#B07AA1',        # Purple - Interpretation
        'bg_light': '#F5F5F5',
        'text_dark': '#2D2D2D',
        'accent': '#EDC948',        # Yellow accent
    }

    # ============ TITLE ============
    ax.text(10, 11.5, 'Explainable AI Workflow for Heat-Health Attribution',
            fontsize=22, fontweight='bold', ha='center', color=colors['text_dark'])
    ax.text(10, 11.0, 'From Black-Box Predictions to Interpretable, Actionable Insights',
            fontsize=13, ha='center', style='italic', color=colors['text_dark'], alpha=0.8)

    # ============ WORKFLOW STAGES ============

    # STAGE 1: INPUT DATA
    stage1_y = 9.0
    stage1_height = 1.5

    input_box = FancyBboxPatch((0.5, stage1_y), 3.5, stage1_height,
                               boxstyle="round,pad=0.12",
                               edgecolor=colors['text_dark'],
                               facecolor=colors['bg_light'],
                               alpha=0.5, linewidth=2.5)
    ax.add_patch(input_box)

    ax.text(2.25, stage1_y + 1.2, 'Input Features',
            fontsize=12, fontweight='bold', ha='center', color=colors['text_dark'])
    features = ['Temperature', 'Humidity', 'Age', 'Urbanization', 'SES Index']
    for i, feat in enumerate(features):
        y_pos = stage1_y + 0.9 - i*0.18
        ax.text(0.7, y_pos, f'• {feat}', fontsize=8, ha='left')

    ax.text(2.25, stage1_y + 0.1, 'X = {x₁, x₂, ..., xₙ}',
            fontsize=9, ha='center', style='italic', color=colors['text_dark'], alpha=0.7)

    # STAGE 2: ML MODEL (BLACK BOX)
    stage2_y = 9.0
    stage2_x = 5.0

    model_box = FancyBboxPatch((stage2_x, stage2_y), 3.0, stage1_height,
                               boxstyle="round,pad=0.12",
                               edgecolor=colors['model'],
                               facecolor=colors['model'],
                               alpha=0.25, linewidth=2.5)
    ax.add_patch(model_box)

    ax.text(stage2_x + 1.5, stage2_y + 1.2, 'ML Model',
            fontsize=12, fontweight='bold', ha='center', color=colors['model'])
    ax.text(stage2_x + 1.5, stage2_y + 0.8, 'Neural Network\nXGBoost\nRandom Forest',
            fontsize=9, ha='center', style='italic')

    # Question mark to indicate "black box"
    ax.text(stage2_x + 1.5, stage2_y + 0.3, '?',
            fontsize=40, ha='center', va='center', color=colors['model'], alpha=0.3)

    # STAGE 3: PREDICTION OUTPUT
    stage3_y = 9.0
    stage3_x = 9.0

    output_box = FancyBboxPatch((stage3_x, stage3_y), 3.0, stage1_height,
                                boxstyle="round,pad=0.12",
                                edgecolor=colors['output'],
                                facecolor=colors['output'],
                                alpha=0.2, linewidth=2.5)
    ax.add_patch(output_box)

    ax.text(stage3_x + 1.5, stage3_y + 1.2, 'Prediction',
            fontsize=12, fontweight='bold', ha='center', color=colors['output'])
    ax.text(stage3_x + 1.5, stage3_y + 0.7, 'ŷ = f(X)',
            fontsize=14, ha='center', fontweight='bold', color=colors['output'])
    ax.text(stage3_x + 1.5, stage3_y + 0.3, 'Heat-related\nmortality risk',
            fontsize=9, ha='center', style='italic')

    # Arrows between stages 1-2-3
    arrow_props = dict(arrowstyle='->', mutation_scale=25, linewidth=3,
                      color=colors['text_dark'], alpha=0.6)
    ax.annotate('', xy=(stage2_x, stage2_y + stage1_height/2),
                xytext=(4.0, stage1_y + stage1_height/2), arrowprops=arrow_props)
    ax.annotate('', xy=(stage3_x, stage3_y + stage1_height/2),
                xytext=(stage2_x + 3.0, stage2_y + stage1_height/2), arrowprops=arrow_props)

    # ============ XAI METHODS (BELOW) ============
    xai_y = 6.5

    # Method 1: SHAP
    shap_x = 1.0
    shap_width = 3.5
    shap_height = 2.0

    shap_box = FancyBboxPatch((shap_x, xai_y), shap_width, shap_height,
                              boxstyle="round,pad=0.12",
                              edgecolor=colors['shap'],
                              facecolor=colors['shap'],
                              alpha=0.2, linewidth=2.5)
    ax.add_patch(shap_box)

    ax.text(shap_x + shap_width/2, xai_y + 1.7, 'SHAP Values',
            fontsize=11, fontweight='bold', ha='center', color=colors['shap'])
    ax.text(shap_x + shap_width/2, xai_y + 1.4, '(Global + Local)',
            fontsize=9, ha='center', style='italic', color=colors['shap'])

    # SHAP value bars (feature importance)
    shap_features = ['Temp', 'Age', 'Urban', 'Humid', 'SES']
    shap_values = [0.85, 0.65, 0.45, 0.35, 0.25]
    bar_start_x = shap_x + 0.3
    bar_y_start = xai_y + 1.1

    for i, (feat, val) in enumerate(zip(shap_features, shap_values)):
        y_pos = bar_y_start - i*0.2
        # Feature name
        ax.text(bar_start_x, y_pos, feat, fontsize=7, ha='left', va='center')
        # Bar
        bar_width = val * 2.5
        bar = Rectangle((bar_start_x + 0.5, y_pos - 0.05), bar_width, 0.1,
                       facecolor=colors['shap'], edgecolor=colors['shap'],
                       alpha=0.6, linewidth=1)
        ax.add_patch(bar)
        # Value
        ax.text(bar_start_x + 0.5 + bar_width + 0.1, y_pos,
               f'{val:.2f}', fontsize=6, ha='left', va='center')

    ax.text(shap_x + shap_width/2, xai_y + 0.15,
           'φᵢ = contribution of feature i',
           fontsize=7, ha='center', style='italic', alpha=0.7)

    # Method 2: LIME
    lime_x = 5.5
    lime_width = 3.5
    lime_height = 2.0

    lime_box = FancyBboxPatch((lime_x, xai_y), lime_width, lime_height,
                              boxstyle="round,pad=0.12",
                              edgecolor=colors['lime'],
                              facecolor=colors['lime'],
                              alpha=0.2, linewidth=2.5)
    ax.add_patch(lime_box)

    ax.text(lime_x + lime_width/2, xai_y + 1.7, 'LIME',
            fontsize=11, fontweight='bold', ha='center', color=colors['lime'])
    ax.text(lime_x + lime_width/2, xai_y + 1.4, '(Local Surrogate)',
            fontsize=9, ha='center', style='italic', color=colors['lime'])

    # LIME local explanation visualization
    ax.text(lime_x + 0.3, xai_y + 1.1, 'Local linear approximation:',
           fontsize=8, ha='left', fontweight='bold')
    ax.text(lime_x + lime_width/2, xai_y + 0.8,
           'g(x) ≈ f(x) near instance',
           fontsize=8, ha='center', style='italic')

    # Simple decision boundary visualization
    circle_center = (lime_x + lime_width/2, xai_y + 0.35)
    # Instance point
    instance = Circle(circle_center, 0.08, facecolor='red', edgecolor='white',
                     linewidth=2, zorder=10)
    ax.add_patch(instance)
    # Perturbed samples
    np.random.seed(42)
    for _ in range(12):
        angle = np.random.uniform(0, 2*np.pi)
        radius = np.random.uniform(0.15, 0.5)
        px = circle_center[0] + radius * np.cos(angle)
        py = circle_center[1] + radius * np.sin(angle)
        sample = Circle((px, py), 0.04, facecolor=colors['lime'],
                       edgecolor=colors['lime'], alpha=0.5)
        ax.add_patch(sample)

    # Method 3: Attention Weights
    attn_x = 10.0
    attn_width = 3.5
    attn_height = 2.0

    attn_box = FancyBboxPatch((attn_x, xai_y), attn_width, attn_height,
                              boxstyle="round,pad=0.12",
                              edgecolor=colors['attention'],
                              facecolor=colors['attention'],
                              alpha=0.2, linewidth=2.5)
    ax.add_patch(attn_box)

    ax.text(attn_x + attn_width/2, xai_y + 1.7, 'Attention Maps',
            fontsize=11, fontweight='bold', ha='center', color=colors['attention'])
    ax.text(attn_x + attn_width/2, xai_y + 1.4, '(Temporal Focus)',
            fontsize=9, ha='center', style='italic', color=colors['attention'])

    # Attention heatmap visualization (simplified)
    ax.text(attn_x + 0.3, xai_y + 1.1, 'Lag days importance:',
           fontsize=8, ha='left', fontweight='bold')

    # Heatmap bars
    attn_weights = [0.2, 0.4, 0.7, 0.95, 1.0, 0.85, 0.5, 0.25]
    heatmap_y = xai_y + 0.3
    for i, weight in enumerate(attn_weights):
        x_pos = attn_x + 0.4 + i * 0.35
        intensity = weight
        bar = Rectangle((x_pos, heatmap_y), 0.3, 0.5,
                       facecolor=colors['attention'],
                       edgecolor=colors['attention'],
                       alpha=0.2 + intensity*0.6, linewidth=1)
        ax.add_patch(bar)
        ax.text(x_pos + 0.15, heatmap_y - 0.1, f'{i}',
               fontsize=6, ha='center', va='top')

    ax.text(attn_x + attn_width/2, heatmap_y - 0.25,
           'Days before event',
           fontsize=7, ha='center', style='italic', alpha=0.7)

    # Method 4: Partial Dependence
    pdp_x = 14.5
    pdp_width = 3.5
    pdp_height = 2.0

    pdp_box = FancyBboxPatch((pdp_x, xai_y), pdp_width, pdp_height,
                             boxstyle="round,pad=0.12",
                             edgecolor=colors['output'],
                             facecolor=colors['output'],
                             alpha=0.2, linewidth=2.5)
    ax.add_patch(pdp_box)

    ax.text(pdp_x + pdp_width/2, xai_y + 1.7, 'Partial Dependence',
            fontsize=11, fontweight='bold', ha='center', color=colors['output'])
    ax.text(pdp_x + pdp_width/2, xai_y + 1.4, '(Feature Effects)',
            fontsize=9, ha='center', style='italic', color=colors['output'])

    # PDP curve
    ax.text(pdp_x + 0.3, xai_y + 1.1, 'Temperature effect:',
           fontsize=8, ha='left', fontweight='bold')

    # Simple PDP curve
    x_curve = np.linspace(0, 1, 50)
    y_curve = 0.3 + 0.5 * (1 / (1 + np.exp(-10*(x_curve-0.5))))  # Sigmoid-like
    x_plot = pdp_x + 0.5 + x_curve * 2.5
    y_plot = xai_y + 0.15 + y_curve * 0.7

    ax.plot(x_plot, y_plot, color=colors['output'], linewidth=2.5, alpha=0.8)
    ax.fill_between(x_plot, xai_y + 0.15, y_plot,
                    color=colors['output'], alpha=0.2)

    # Axes
    ax.plot([pdp_x + 0.5, pdp_x + 3], [xai_y + 0.15, xai_y + 0.15],
           color=colors['text_dark'], linewidth=1, alpha=0.5)
    ax.text(pdp_x + 1.75, xai_y + 0.05, 'Temperature',
           fontsize=7, ha='center', style='italic')
    ax.text(pdp_x + 0.35, xai_y + 0.5, 'Risk',
           fontsize=7, ha='center', style='italic', rotation=90)

    # Arrows from model to XAI methods
    arrow_xai = dict(arrowstyle='->', mutation_scale=20, linewidth=2,
                    color=colors['text_dark'], alpha=0.4, linestyle='--')

    centers = [(shap_x + shap_width/2, xai_y + shap_height),
               (lime_x + lime_width/2, xai_y + lime_height),
               (attn_x + attn_width/2, xai_y + attn_height),
               (pdp_x + pdp_width/2, xai_y + pdp_height)]

    for cx, cy in centers:
        ax.annotate('', xy=(cx, cy), xytext=(stage2_x + 1.5, stage2_y),
                   arrowprops=arrow_xai)

    # ============ INTERPRETATION LAYER ============
    interp_y = 3.5
    interp_height = 2.0

    interp_box = FancyBboxPatch((1.0, interp_y), 16.0, interp_height,
                                boxstyle="round,pad=0.15",
                                edgecolor=colors['accent'],
                                facecolor=colors['accent'],
                                alpha=0.15, linewidth=3)
    ax.add_patch(interp_box)

    ax.text(9, interp_y + 1.7, 'Interpretation & Insights',
            fontsize=13, fontweight='bold', ha='center', color=colors['text_dark'])

    insights = [
        ('Global Understanding', 'Which features drive heat-health risk across all cases?', 3),
        ('Local Explanations', 'Why did the model predict high risk for this individual?', 9),
        ('Temporal Patterns', 'Which lag periods are most critical for intervention?', 15),
    ]

    for title, desc, x_pos in insights:
        ax.text(x_pos, interp_y + 1.2, title,
               fontsize=10, fontweight='bold', ha='center', color=colors['text_dark'])
        ax.text(x_pos, interp_y + 0.7, desc,
               fontsize=8, ha='center', style='italic', color=colors['text_dark'],
               alpha=0.8, wrap=True)

        # Check icon
        check = Circle((x_pos - 2.2, interp_y + 1.2), 0.15,
                      facecolor=colors['accent'], edgecolor='white',
                      linewidth=2, zorder=10)
        ax.add_patch(check)
        ax.text(x_pos - 2.2, interp_y + 1.2, '✓',
               fontsize=10, fontweight='bold', ha='center', va='center',
               color='white', zorder=11)

    # Arrows from XAI to interpretation
    for cx, _ in centers:
        arrow = FancyArrowPatch((cx, xai_y),
                               (cx, interp_y + interp_height),
                               arrowstyle='->', mutation_scale=20,
                               linewidth=2, color=colors['text_dark'], alpha=0.5)
        ax.add_patch(arrow)

    # ============ ACTIONABLE OUTPUTS ============
    action_y = 1.0
    action_height = 1.8

    action_box = FancyBboxPatch((1.0, action_y), 16.0, action_height,
                                boxstyle="round,pad=0.15",
                                edgecolor=colors['model'],
                                facecolor=colors['bg_light'],
                                alpha=0.4, linewidth=3)
    ax.add_patch(action_box)

    ax.text(9, action_y + 1.5, 'Actionable Outputs for Decision-Making',
            fontsize=13, fontweight='bold', ha='center', color=colors['model'])

    actions = [
        ('Targeted\nInterventions', '→ Identify high-risk populations', 2.5),
        ('Early Warning\nValidation', '→ Verify model reasoning', 6.5),
        ('Policy\nRecommendations', '→ Evidence-based strategies', 10.5),
        ('Model\nImprovement', '→ Identify data gaps', 14.5),
    ]

    for title, desc, x_pos in actions:
        ax.text(x_pos, action_y + 1.0, title,
               fontsize=9, fontweight='bold', ha='center', color=colors['model'])
        ax.text(x_pos, action_y + 0.5, desc,
               fontsize=8, ha='center', style='italic', alpha=0.8)

    # Arrow from interpretation to actions
    arrow_action = FancyArrowPatch((9, interp_y),
                                  (9, action_y + action_height),
                                  arrowstyle='->', mutation_scale=30,
                                  linewidth=3, color=colors['text_dark'], alpha=0.6)
    ax.add_patch(arrow_action)

    # ============ KEY BENEFITS SIDEBAR ============
    benefit_x = 18.2
    benefit_y = 3.5
    benefit_width = 1.5
    benefit_height = 7.0

    benefit_bg = Rectangle((benefit_x, benefit_y), benefit_width, benefit_height,
                           facecolor=colors['bg_light'], edgecolor=colors['text_dark'],
                           alpha=0.4, linewidth=2)
    ax.add_patch(benefit_bg)

    ax.text(benefit_x + benefit_width/2, benefit_y + benefit_height - 0.3,
           'XAI\nBenefits',
           fontsize=10, fontweight='bold', ha='center', color=colors['text_dark'])

    benefits = [
        ('Trust', 9.5),
        ('Compliance', 8.5),
        ('Debugging', 7.5),
        ('Discovery', 6.5),
        ('Fairness', 5.5),
        ('Safety', 4.5),
    ]

    for text, y_pos in benefits:
        # Icon
        icon = Circle((benefit_x + 0.3, y_pos), 0.12,
                     facecolor=colors['accent'], edgecolor='white',
                     linewidth=1.5, zorder=10)
        ax.add_patch(icon)
        # Text
        ax.text(benefit_x + 0.55, y_pos, text,
               fontsize=8, ha='left', va='center', fontweight='bold')

    # ============ FOOTER ============
    ax.text(10, 0.4,
            'XAI ensures ML models are transparent, trustworthy, and actionable | Critical for clinical and policy applications',
            fontsize=8, ha='center', style='italic', color=colors['text_dark'], alpha=0.6)

    ax.text(10, 0.12,
            'Note: Values are illustrative. Actual estimates require epidemiological data '
            'with measured confounders and validated temperature exposure models.',
            fontsize=7, ha='center', color=colors['text_dark'], alpha=0.55)

    plt.tight_layout()
    return fig, ax


if __name__ == "__main__":
    fig, ax = create_explainable_ai_workflow()

    # Save outputs
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_svg = OUTPUT_DIR / "ml_04_explainable_ai_workflow.svg"
    plt.savefig(output_svg, format='svg', bbox_inches='tight', dpi=300)

    output_png = OUTPUT_DIR / "ml_04_explainable_ai_workflow.png"
    plt.savefig(output_png, format='png', bbox_inches='tight', dpi=300)

    print(f"Explainable AI Workflow diagram saved!")
    print(f"SVG: {output_svg}")
    print(f"PNG: {output_png}")
    plt.show()
