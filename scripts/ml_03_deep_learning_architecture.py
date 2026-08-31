"""
Deep Learning Architecture for Heat-Health Attribution
=======================================================

Technical diagram showing neural network architectures applied to heat-health
attribution, including CNN-LSTM for spatial-temporal modeling, attention
mechanisms for lag effects, and multi-task learning for simultaneous prediction.

Key Architectures:
- ConvLSTM for spatial-temporal heat exposure
- Attention-based DLNM replacement
- Multi-task networks for stratified outcomes
- Ensemble architectures

Author: Climate-Health Attribution Team
Date: October 2025
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon
import numpy as np
from pathlib import Path

# Figures are written relative to this script, not to an absolute local path.
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"

def create_deep_learning_architecture():
    """
    Create technical deep learning architecture diagram
    with proper visual hierarchy and spacing.
    """

    # Set up figure
    fig, ax = plt.subplots(figsize=(18, 14), dpi=300)
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 14)
    ax.axis('off')

    # Professional color palette
    colors = {
        'input': '#4E79A7',        # Blue - Input
        'conv': '#F28E2B',         # Orange - Convolution
        'lstm': '#E15759',         # Red - LSTM
        'attention': '#76B7B2',    # Teal - Attention
        'dense': '#59A14F',        # Green - Dense
        'output': '#EDC948',       # Yellow - Output
        'bg_light': '#F5F5F5',
        'text_dark': '#2D2D2D',
    }

    # ============ TITLE ============
    ax.text(9, 13.5, 'Deep Learning Architecture for Heat-Health Attribution',
            fontsize=22, fontweight='bold', ha='center', color=colors['text_dark'])
    ax.text(9, 13.0, 'ConvLSTM with Attention Mechanism for Spatial-Temporal Prediction',
            fontsize=13, ha='center', style='italic', color=colors['text_dark'], alpha=0.8)

    # ============ INPUT LAYER ============
    input_y = 11.5
    input_height = 1.2

    # Multi-source input data
    input_sources = [
        ('Temperature\nGrid Data', 1.5, colors['input']),
        ('Humidity\nSatellite', 4.5, colors['input']),
        ('Population\nDensity', 7.5, colors['input']),
        ('Socioeconomic\nFactors', 10.5, colors['input']),
        ('Historical\nHealth Data', 13.5, colors['input']),
    ]

    ax.text(9, input_y + input_height + 0.3, 'Input Layer: Multi-Source Data',
            fontsize=12, fontweight='bold', ha='center', color=colors['input'])

    for label, x, color in input_sources:
        box = FancyBboxPatch((x-0.7, input_y), 1.4, input_height,
                            boxstyle="round,pad=0.08",
                            edgecolor=color, facecolor=color,
                            alpha=0.2, linewidth=2)
        ax.add_patch(box)
        ax.text(x, input_y + input_height/2, label,
               fontsize=8, ha='center', va='center', fontweight='bold')

        # Dimension annotation
        ax.text(x, input_y - 0.2, 'T×H×W',
               fontsize=7, ha='center', va='top', style='italic', alpha=0.6)

    # ============ CONVOLUTIONAL LAYER ============
    conv_y = 9.2
    conv_height = 1.4

    ax.text(9, conv_y + conv_height + 0.4, 'Spatial Feature Extraction: CNN Layers',
            fontsize=12, fontweight='bold', ha='center', color=colors['conv'])

    # CNN blocks
    cnn_blocks = [
        ('Conv2D\n32 filters\n3×3', 2.5),
        ('Conv2D\n64 filters\n3×3', 5.5),
        ('Conv2D\n128 filters\n3×3', 8.5),
        ('MaxPool\n2×2', 11.5),
    ]

    for i, (label, x) in enumerate(cnn_blocks):
        # Create 3D-looking blocks
        box = FancyBboxPatch((x-0.8, conv_y), 1.6, conv_height,
                            boxstyle="round,pad=0.08",
                            edgecolor=colors['conv'], facecolor=colors['conv'],
                            alpha=0.25, linewidth=2.5)
        ax.add_patch(box)

        # Add depth effect
        depth_offset = 0.1
        for d in range(3):
            shadow = Rectangle((x-0.8+d*depth_offset, conv_y+d*depth_offset),
                             1.6, conv_height,
                             facecolor=colors['conv'], edgecolor='none',
                             alpha=0.05, zorder=0)
            ax.add_patch(shadow)

        ax.text(x, conv_y + conv_height/2, label,
               fontsize=8, ha='center', va='center', fontweight='bold')

        # Arrows between blocks
        if i < len(cnn_blocks) - 1:
            arrow = FancyArrowPatch((x+0.8, conv_y + conv_height/2),
                                   (cnn_blocks[i+1][1]-0.8, conv_y + conv_height/2),
                                   arrowstyle='->', mutation_scale=15,
                                   linewidth=2, color=colors['text_dark'], alpha=0.5)
            ax.add_patch(arrow)

    # Arrows from input to CNN
    for x_in, _, _ in [(1.5, '', ''), (7.5, '', ''), (13.5, '', '')]:
        arrow = FancyArrowPatch((x_in, input_y),
                               (7, conv_y + conv_height),
                               arrowstyle='->', mutation_scale=12,
                               linewidth=1.5, color=colors['text_dark'],
                               alpha=0.3, linestyle='--')
        ax.add_patch(arrow)

    # ============ LSTM LAYER ============
    lstm_y = 6.5
    lstm_height = 1.5

    ax.text(9, lstm_y + lstm_height + 0.4, 'Temporal Sequence Modeling: LSTM Layers',
            fontsize=12, fontweight='bold', ha='center', color=colors['lstm'])

    # LSTM cells
    lstm_positions = [3, 6, 9, 12]
    for i, x in enumerate(lstm_positions):
        # LSTM cell
        cell = FancyBboxPatch((x-0.7, lstm_y), 1.4, lstm_height,
                             boxstyle="round,pad=0.1",
                             edgecolor=colors['lstm'], facecolor=colors['lstm'],
                             alpha=0.25, linewidth=2.5)
        ax.add_patch(cell)

        # Internal structure indicators
        ax.text(x, lstm_y + lstm_height - 0.3, f'LSTM_{i+1}',
               fontsize=9, ha='center', va='center', fontweight='bold')
        ax.text(x, lstm_y + 0.5, '256 units',
               fontsize=7, ha='center', va='center', style='italic')

        # Gates visualization (small boxes)
        gate_y = lstm_y + 0.25
        gate_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
        for g, gc in enumerate(gate_colors):
            gate = Rectangle((x-0.5+g*0.25, lstm_y + 0.1), 0.2, 0.15,
                           facecolor=gc, edgecolor=gc, alpha=0.6)
            ax.add_patch(gate)

        # Recurrent connections
        if i < len(lstm_positions) - 1:
            # Forward arrow
            arrow = FancyArrowPatch((x+0.7, lstm_y + lstm_height/2),
                                   (lstm_positions[i+1]-0.7, lstm_y + lstm_height/2),
                                   arrowstyle='->', mutation_scale=15,
                                   linewidth=2, color=colors['lstm'], alpha=0.6)
            ax.add_patch(arrow)

            # Recurrent arc (above)
            arc_y = lstm_y + lstm_height + 0.1
            ax.plot([x-0.3, x, x+0.3], [arc_y, arc_y+0.2, arc_y],
                   color=colors['lstm'], linewidth=1.5, alpha=0.4)
            ax.arrow(x+0.2, arc_y+0.05, 0.05, -0.05,
                    head_width=0.08, head_length=0.05,
                    fc=colors['lstm'], ec=colors['lstm'], alpha=0.4)

    # Arrow from CNN to LSTM
    arrow = FancyArrowPatch((7, conv_y),
                           (7.5, lstm_y + lstm_height),
                           arrowstyle='->', mutation_scale=20,
                           linewidth=2.5, color=colors['text_dark'], alpha=0.5)
    ax.add_patch(arrow)

    # ============ ATTENTION MECHANISM ============
    attn_y = 4.2
    attn_height = 1.3

    ax.text(9, attn_y + attn_height + 0.4, 'Attention Mechanism: Temporal Weighting',
            fontsize=12, fontweight='bold', ha='center', color=colors['attention'])

    # Attention visualization
    attn_box = FancyBboxPatch((3, attn_y), 12, attn_height,
                             boxstyle="round,pad=0.1",
                             edgecolor=colors['attention'],
                             facecolor=colors['attention'],
                             alpha=0.15, linewidth=2.5)
    ax.add_patch(attn_box)

    # Attention weights visualization (gradient bars)
    attn_weights = [0.1, 0.3, 0.5, 0.8, 1.0, 0.9, 0.6, 0.3]
    bar_width = 1.2
    for i, weight in enumerate(attn_weights):
        x = 4 + i * 1.3
        bar = Rectangle((x, attn_y + 0.2), bar_width, weight * 0.7,
                       facecolor=colors['attention'],
                       edgecolor=colors['attention'],
                       alpha=0.3 + weight*0.4, linewidth=1)
        ax.add_patch(bar)
        ax.text(x + bar_width/2, attn_y + 0.1, f't-{7-i}',
               fontsize=7, ha='center', va='top')

    ax.text(9, attn_y + attn_height - 0.2, 'α₁, α₂, ..., αₜ (attention weights)',
           fontsize=9, ha='center', va='center', style='italic')

    # Arrows from LSTM to Attention
    for x in [6, 9]:
        arrow = FancyArrowPatch((x, lstm_y),
                               (x, attn_y + attn_height),
                               arrowstyle='->', mutation_scale=15,
                               linewidth=2, color=colors['text_dark'], alpha=0.4)
        ax.add_patch(arrow)

    # ============ DENSE LAYERS ============
    dense_y = 2.2
    dense_height = 1.2

    ax.text(9, dense_y + dense_height + 0.4, 'Fully Connected Layers',
            fontsize=12, fontweight='bold', ha='center', color=colors['dense'])

    dense_layers = [
        ('Dense\n512 units\nReLU', 4),
        ('Dropout\n0.3', 7),
        ('Dense\n256 units\nReLU', 10),
        ('Dropout\n0.2', 13),
    ]

    for label, x in dense_layers:
        box = FancyBboxPatch((x-0.8, dense_y), 1.6, dense_height,
                            boxstyle="round,pad=0.08",
                            edgecolor=colors['dense'],
                            facecolor=colors['dense'],
                            alpha=0.2, linewidth=2)
        ax.add_patch(box)
        ax.text(x, dense_y + dense_height/2, label,
               fontsize=8, ha='center', va='center', fontweight='bold')

    # Connect dense layers
    for i in range(len(dense_layers)-1):
        arrow = FancyArrowPatch((dense_layers[i][1]+0.8, dense_y + dense_height/2),
                               (dense_layers[i+1][1]-0.8, dense_y + dense_height/2),
                               arrowstyle='->', mutation_scale=15,
                               linewidth=2, color=colors['text_dark'], alpha=0.5)
        ax.add_patch(arrow)

    # Arrow from attention to dense
    arrow = FancyArrowPatch((9, attn_y),
                           (7, dense_y + dense_height),
                           arrowstyle='->', mutation_scale=20,
                           linewidth=2.5, color=colors['text_dark'], alpha=0.5)
    ax.add_patch(arrow)

    # ============ OUTPUT LAYER ============
    output_y = 0.4
    output_height = 1.0

    ax.text(9, output_y + output_height + 0.3, 'Output Layer: Multi-Task Predictions',
            fontsize=12, fontweight='bold', ha='center', color=colors['output'])

    outputs = [
        ('Mortality\nRisk', 3),
        ('Hospital\nAdmissions', 6),
        ('Attributable\nFraction', 9),
        ('Confidence\nIntervals', 12),
        ('Vulnerability\nScore', 15),
    ]

    for label, x in outputs:
        box = FancyBboxPatch((x-0.9, output_y), 1.8, output_height,
                            boxstyle="round,pad=0.08",
                            edgecolor=colors['output'],
                            facecolor=colors['output'],
                            alpha=0.3, linewidth=2)
        ax.add_patch(box)
        ax.text(x, output_y + output_height/2, label,
               fontsize=8, ha='center', va='center', fontweight='bold')

    # Arrows from dense to outputs
    for _, x_out in outputs:
        arrow = FancyArrowPatch((10.5, dense_y),
                               (x_out, output_y + output_height),
                               arrowstyle='->', mutation_scale=12,
                               linewidth=1.5, color=colors['text_dark'],
                               alpha=0.3, linestyle='--')
        ax.add_patch(arrow)

    # ============ SIDE PANEL: KEY INNOVATIONS ============
    panel_x = 16.2
    panel_y = 2
    panel_width = 1.5
    panel_height = 10

    panel_bg = Rectangle((panel_x, panel_y), panel_width, panel_height,
                         facecolor=colors['bg_light'], edgecolor=colors['text_dark'],
                         alpha=0.3, linewidth=1.5)
    ax.add_patch(panel_bg)

    ax.text(panel_x + panel_width/2, panel_y + panel_height - 0.3,
           'Key\nFeatures',
           fontsize=10, fontweight='bold', ha='center', color=colors['text_dark'])

    innovations = [
        ('1', 'Spatial-\ntemporal\nlearning', 10.5),
        ('2', 'Attention\nfor lag\neffects', 8.8),
        ('3', 'Multi-task\noutputs', 7.1),
        ('4', 'End-to-end\ntraining', 5.4),
        ('5', 'Transfer\nlearning\nacross cities', 3.2),
    ]

    for num, text, y_pos in innovations:
        # Number circle
        circle = Circle((panel_x + 0.35, y_pos), 0.2,
                       facecolor=colors['output'], edgecolor='white',
                       linewidth=2, zorder=10)
        ax.add_patch(circle)
        ax.text(panel_x + 0.35, y_pos, num,
               fontsize=9, fontweight='bold', ha='center', va='center',
               color='white', zorder=11)

        # Text
        ax.text(panel_x + 0.7, y_pos, text,
               fontsize=7, ha='left', va='center')

    # ============ FOOTER ============
    ax.text(8, 0.1,
            'Architecture based on ConvLSTM + Attention | Trainable parameters: ~2.5M | Input: 30-day sequences',
            fontsize=8, ha='center', style='italic', color=colors['text_dark'], alpha=0.6)

    plt.tight_layout()
    return fig, ax


if __name__ == "__main__":
    fig, ax = create_deep_learning_architecture()

    # Save outputs
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_svg = OUTPUT_DIR / "ml_03_deep_learning_architecture.svg"
    plt.savefig(output_svg, format='svg', bbox_inches='tight', dpi=300)

    output_png = OUTPUT_DIR / "ml_03_deep_learning_architecture.png"
    plt.savefig(output_png, format='png', bbox_inches='tight', dpi=300)

    print(f"Deep Learning Architecture diagram saved!")
    print(f"SVG: {output_svg}")
    print(f"PNG: {output_png}")
    plt.show()
