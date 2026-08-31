"""
DLNM Methodology Diagram
Explains how Distributed Lag Non-Linear Models work for heat health attribution
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import numpy as np
from pathlib import Path

# Figures are written relative to this script, so the working directory does not matter.
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Set up figure
fig = plt.figure(figsize=(18, 12), dpi=300)

# Create custom layout
ax_main = plt.subplot2grid((3, 3), (0, 0), colspan=3, rowspan=1)
ax_basis1 = plt.subplot2grid((3, 3), (1, 0))
ax_basis2 = plt.subplot2grid((3, 3), (1, 1))
ax_crossbasis = plt.subplot2grid((3, 3), (1, 2), projection='3d')
ax_workflow = plt.subplot2grid((3, 3), (2, 0), colspan=3)

# ===== MAIN TITLE AND CONCEPT =====
ax_main.set_xlim(0, 10)
ax_main.set_ylim(0, 10)
ax_main.axis('off')

ax_main.text(5, 9, 'Distributed Lag Non-Linear Models (DLNM) for Heat Attribution',
             fontsize=20, fontweight='bold', ha='center')

# Equation box
eq_box = FancyBboxPatch((1, 6.5), 8, 2,
                        boxstyle="round,pad=0.15",
                        edgecolor='#1f77b4', facecolor='#e6f2ff', linewidth=2)
ax_main.add_patch(eq_box)

ax_main.text(5, 8, 'General DLNM Model', fontsize=14, fontweight='bold', ha='center')
ax_main.text(5, 7.4, r'log[E(Y)] = α + s(x, lag; β) + Σ covariates',
             fontsize=13, ha='center', family='monospace',
             bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor='black', linewidth=1.5))
ax_main.text(5, 6.85, 's(x, lag; β) = cross-basis function (combines exposure-response and lag structure)',
             fontsize=10, ha='center', style='italic')

# Components explanation
ax_main.text(1.5, 5.8, 'Where:', fontsize=11, fontweight='bold', ha='left')
ax_main.text(1.7, 5.4, 'Y = Health outcome (mortality, hospitalizations)', fontsize=10, ha='left')
ax_main.text(1.7, 5.1, 'x = Temperature exposure', fontsize=10, ha='left')
ax_main.text(1.7, 4.8, 'lag = Time lag (days)', fontsize=10, ha='left')
ax_main.text(1.7, 4.5, 'β = Model parameters', fontsize=10, ha='left')

ax_main.text(6, 5.8, 'Key Innovation:', fontsize=11, fontweight='bold', ha='left')
ax_main.text(6.2, 5.4, '• Models non-linear AND delayed effects simultaneously', fontsize=10, ha='left')
ax_main.text(6.2, 5.1, '• Uses splines or natural cubic splines', fontsize=10, ha='left')
ax_main.text(6.2, 4.8, '• Estimates cumulative risk over lag period', fontsize=10, ha='left')
ax_main.text(6.2, 4.5, '• Flexible - adapts to data', fontsize=10, ha='left')

# DLNM construction boxes
construct_y = 2.5
box_width = 2.5
spacing = 0.3

# Box 1: Temperature basis
temp_box = FancyBboxPatch((0.5, construct_y), box_width, 1.2,
                          boxstyle="round,pad=0.1",
                          edgecolor='#d62728', facecolor='#d62728', alpha=0.2, linewidth=2)
ax_main.add_patch(temp_box)
ax_main.text(1.75, construct_y + 0.9, 'Temperature', fontsize=11, fontweight='bold', ha='center', color='#d62728')
ax_main.text(1.75, construct_y + 0.5, 'Basis Function', fontsize=11, fontweight='bold', ha='center', color='#d62728')
ax_main.text(1.75, construct_y + 0.1, '(Non-linear)', fontsize=9, ha='center')

# Multiplication symbol
ax_main.text(3.25, construct_y + 0.6, '⊗', fontsize=30, ha='center', va='center', fontweight='bold')

# Box 2: Lag basis
lag_box = FancyBboxPatch((3.8, construct_y), box_width, 1.2,
                         boxstyle="round,pad=0.1",
                         edgecolor='#ff7f0e', facecolor='#ff7f0e', alpha=0.2, linewidth=2)
ax_main.add_patch(lag_box)
ax_main.text(5.05, construct_y + 0.9, 'Lag', fontsize=11, fontweight='bold', ha='center', color='#ff7f0e')
ax_main.text(5.05, construct_y + 0.5, 'Basis Function', fontsize=11, fontweight='bold', ha='center', color='#ff7f0e')
ax_main.text(5.05, construct_y + 0.1, '(Distributed)', fontsize=9, ha='center')

# Equals symbol
ax_main.text(6.55, construct_y + 0.6, '=', fontsize=30, ha='center', va='center', fontweight='bold')

# Box 3: Cross-basis
cross_box = FancyBboxPatch((7.1, construct_y), box_width, 1.2,
                           boxstyle="round,pad=0.1",
                           edgecolor='#2ca02c', facecolor='#2ca02c', alpha=0.2, linewidth=2)
ax_main.add_patch(cross_box)
ax_main.text(8.35, construct_y + 0.9, 'Cross-Basis', fontsize=11, fontweight='bold', ha='center', color='#2ca02c')
ax_main.text(8.35, construct_y + 0.5, 'Function', fontsize=11, fontweight='bold', ha='center', color='#2ca02c')
ax_main.text(8.35, construct_y + 0.1, '(2D surface)', fontsize=9, ha='center')

ax_main.text(5, 1.5, 'Cross-basis = Tensor product of exposure and lag dimensions',
             fontsize=11, ha='center', style='italic',
             bbox=dict(boxstyle='round,pad=0.4', facecolor='lightyellow', alpha=0.7))

# ===== BASIS 1: Temperature (Non-linear) =====
temps = np.linspace(0, 40, 100)
# Natural cubic spline basis functions
basis1 = 0.6 * np.exp(-((temps - 10) / 8) ** 2)
basis2 = 0.8 * np.exp(-((temps - 20) / 6) ** 2)
basis3 = 1.0 * np.exp(-((temps - 30) / 8) ** 2)

ax_basis1.plot(temps, basis1, linewidth=2, label='Basis 1', color='#1f77b4')
ax_basis1.plot(temps, basis2, linewidth=2, label='Basis 2', color='#ff7f0e')
ax_basis1.plot(temps, basis3, linewidth=2, label='Basis 3', color='#2ca02c')
ax_basis1.set_xlabel('Temperature (°C)', fontsize=11, fontweight='bold')
ax_basis1.set_ylabel('Basis Value', fontsize=11, fontweight='bold')
ax_basis1.set_title('A. Temperature Basis Functions\n(Natural Cubic Spline)', fontsize=12, fontweight='bold')
ax_basis1.legend(fontsize=9, loc='upper left')
ax_basis1.grid(True, alpha=0.3)
ax_basis1.axvline(x=21, color='red', linestyle='--', alpha=0.5, linewidth=1.5, label='MMT')

# Add annotation
ax_basis1.text(20, 0.85, 'Knots placed\nat key temperatures',
               fontsize=9, ha='center',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.5))

# ===== BASIS 2: Lag (Distributed) =====
lags = np.arange(0, 21)
# Lag basis functions
lag_basis1 = np.exp(-0.1 * lags)
lag_basis2 = lags * np.exp(-0.2 * lags)
lag_basis3 = (lags ** 2) * np.exp(-0.3 * lags)

ax_basis2.plot(lags, lag_basis1, linewidth=2, marker='o', markersize=4, label='Basis 1', color='#d62728')
ax_basis2.plot(lags, lag_basis2, linewidth=2, marker='s', markersize=4, label='Basis 2', color='#9467bd')
ax_basis2.plot(lags, lag_basis3, linewidth=2, marker='^', markersize=4, label='Basis 3', color='#8c564b')
ax_basis2.set_xlabel('Lag (days)', fontsize=11, fontweight='bold')
ax_basis2.set_ylabel('Basis Value', fontsize=11, fontweight='bold')
ax_basis2.set_title('B. Lag Basis Functions\n(Polynomial or Spline)', fontsize=12, fontweight='bold')
ax_basis2.legend(fontsize=9, loc='upper right')
ax_basis2.grid(True, alpha=0.3)

# Add annotation
ax_basis2.text(10, 0.8, 'Captures immediate\nand delayed effects',
               fontsize=9, ha='center',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.5))

# ===== CROSS-BASIS 3D VISUALIZATION =====
temp_range = np.linspace(0, 40, 30)
lag_range = np.linspace(0, 20, 30)
T, L = np.meshgrid(temp_range, lag_range)

# Create realistic cross-basis surface
# Heat effect: increases with temperature, decreases with lag
heat_effect = (1 + 0.15 * (T - 21) * (T > 21)) * np.exp(-0.2 * L)
# Add some cold effect
cold_effect = (1 + 0.1 * (21 - T) * (T < 21)) * np.exp(-0.15 * L)
RR_surface = np.maximum(heat_effect, cold_effect)

surf = ax_crossbasis.plot_surface(T, L, RR_surface, cmap='RdYlBu_r', alpha=0.9,
                                  edgecolor='none', antialiased=True)

ax_crossbasis.set_xlabel('Temp (°C)', fontsize=10, fontweight='bold', labelpad=5)
ax_crossbasis.set_ylabel('Lag (days)', fontsize=10, fontweight='bold', labelpad=5)
ax_crossbasis.set_zlabel('Log RR', fontsize=10, fontweight='bold', labelpad=5)
ax_crossbasis.set_title('C. Cross-Basis Surface\n(2D Tensor Product)', fontsize=12, fontweight='bold')
ax_crossbasis.view_init(elev=20, azim=45)

# ===== WORKFLOW =====
ax_workflow.set_xlim(0, 14)
ax_workflow.set_ylim(0, 8)
ax_workflow.axis('off')

ax_workflow.text(7, 7.5, 'DLNM Workflow for Heat Attribution', fontsize=14, fontweight='bold', ha='center')

# Step boxes
step_y = 5.5
box_h = 1.8

# Step 1
step1_box = FancyBboxPatch((0.3, step_y), 2, box_h,
                           boxstyle="round,pad=0.1",
                           edgecolor='#1f77b4', facecolor='#1f77b4', alpha=0.15, linewidth=2)
ax_workflow.add_patch(step1_box)
ax_workflow.text(1.3, step_y + 1.5, '1. Data Preparation', fontsize=10, fontweight='bold', ha='center')
ax_workflow.text(1.3, step_y + 1.1, '• Daily temperature', fontsize=8, ha='center')
ax_workflow.text(1.3, step_y + 0.8, '• Daily mortality', fontsize=8, ha='center')
ax_workflow.text(1.3, step_y + 0.5, '• Covariates (DOW,', fontsize=8, ha='center')
ax_workflow.text(1.3, step_y + 0.25, '  holidays, trends)', fontsize=8, ha='center')

# Step 2
step2_box = FancyBboxPatch((2.8, step_y), 2, box_h,
                           boxstyle="round,pad=0.1",
                           edgecolor='#1f77b4', facecolor='#1f77b4', alpha=0.15, linewidth=2)
ax_workflow.add_patch(step2_box)
ax_workflow.text(3.8, step_y + 1.5, '2. Define Cross-Basis', fontsize=10, fontweight='bold', ha='center')
ax_workflow.text(3.8, step_y + 1.1, '• Choose spline type', fontsize=8, ha='center')
ax_workflow.text(3.8, step_y + 0.8, '• Set knots/df', fontsize=8, ha='center')
ax_workflow.text(3.8, step_y + 0.5, '• Maximum lag', fontsize=8, ha='center')
ax_workflow.text(3.8, step_y + 0.25, '  (e.g., 21 days)', fontsize=8, ha='center')

# Step 3
step3_box = FancyBboxPatch((5.3, step_y), 2, box_h,
                           boxstyle="round,pad=0.1",
                           edgecolor='#1f77b4', facecolor='#1f77b4', alpha=0.15, linewidth=2)
ax_workflow.add_patch(step3_box)
ax_workflow.text(6.3, step_y + 1.5, '3. Fit Model', fontsize=10, fontweight='bold', ha='center')
ax_workflow.text(6.3, step_y + 1.1, '• GLM/GAM with', fontsize=8, ha='center')
ax_workflow.text(6.3, step_y + 0.8, '  quasi-Poisson', fontsize=8, ha='center')
ax_workflow.text(6.3, step_y + 0.5, '• Estimate β', fontsize=8, ha='center')
ax_workflow.text(6.3, step_y + 0.25, '• Check residuals', fontsize=8, ha='center')

# Step 4
step4_box = FancyBboxPatch((7.8, step_y), 2, box_h,
                           boxstyle="round,pad=0.1",
                           edgecolor='#1f77b4', facecolor='#1f77b4', alpha=0.15, linewidth=2)
ax_workflow.add_patch(step4_box)
ax_workflow.text(8.8, step_y + 1.5, '4. Predict RR', fontsize=10, fontweight='bold', ha='center')
ax_workflow.text(8.8, step_y + 1.1, '• Extract exposure-', fontsize=8, ha='center')
ax_workflow.text(8.8, step_y + 0.8, '  response curve', fontsize=8, ha='center')
ax_workflow.text(8.8, step_y + 0.5, '• Calculate MMT', fontsize=8, ha='center')
ax_workflow.text(8.8, step_y + 0.25, '• Cumulative RR', fontsize=8, ha='center')

# Step 5
step5_box = FancyBboxPatch((10.3, step_y), 2, box_h,
                           boxstyle="round,pad=0.1",
                           edgecolor='#2ca02c', facecolor='#2ca02c', alpha=0.15, linewidth=2)
ax_workflow.add_patch(step5_box)
ax_workflow.text(11.3, step_y + 1.5, '5. Attribution', fontsize=10, fontweight='bold', ha='center', color='#2ca02c')
ax_workflow.text(11.3, step_y + 1.1, '• Apply to factual/CF', fontsize=8, ha='center')
ax_workflow.text(11.3, step_y + 0.8, '• Calculate AN/AF', fontsize=8, ha='center')
ax_workflow.text(11.3, step_y + 0.5, '• Bootstrap CI', fontsize=8, ha='center')
ax_workflow.text(11.3, step_y + 0.25, '• Sensitivity tests', fontsize=8, ha='center')

# Arrows between steps
for x_pos in [2.3, 4.8, 7.3, 9.8]:
    arrow = FancyArrowPatch((x_pos, step_y + 0.9), (x_pos + 0.5, step_y + 0.9),
                           arrowstyle='->', mutation_scale=20, linewidth=2.5, color='black')
    ax_workflow.add_patch(arrow)

# Software box
software_box = FancyBboxPatch((0.3, 2.8), 12, 2,
                              boxstyle="round,pad=0.1",
                              edgecolor='purple', facecolor='lavender', alpha=0.3, linewidth=2)
ax_workflow.add_patch(software_box)
ax_workflow.text(6.3, 4.5, 'R Package: dlnm', fontsize=12, fontweight='bold', ha='center', color='purple')
ax_workflow.text(6.3, 4.1, 'Key Functions:', fontsize=10, fontweight='bold', ha='center')
ax_workflow.text(1, 3.7, '• crossbasis() - Create cross-basis matrix', fontsize=9, ha='left')
ax_workflow.text(1, 3.4, '• crosspred() - Predict RR and CI', fontsize=9, ha='left')
ax_workflow.text(1, 3.1, '• attrdl() - Calculate attributable risk', fontsize=9, ha='left')

ax_workflow.text(7, 3.7, 'Basis options: ns (natural spline), bs (B-spline),', fontsize=9, ha='left')
ax_workflow.text(7, 3.4, 'poly (polynomial), strata (categorical)', fontsize=9, ha='left')
ax_workflow.text(7, 3.1, 'Reference: Gasparrini et al. (2010, 2011)', fontsize=9, ha='left', style='italic')

# Advantages box
adv_box = FancyBboxPatch((0.3, 0.3), 5.5, 2.1,
                         boxstyle="round,pad=0.1",
                         edgecolor='green', facecolor='lightgreen', alpha=0.2, linewidth=1.5)
ax_workflow.add_patch(adv_box)
ax_workflow.text(3.05, 2.1, 'Advantages', fontsize=11, fontweight='bold', ha='center', color='green')
ax_workflow.text(0.6, 1.8, '✓ Flexible non-linear relationships', fontsize=9, ha='left')
ax_workflow.text(0.6, 1.5, '✓ Captures harvesting/displacement', fontsize=9, ha='left')
ax_workflow.text(0.6, 1.2, '✓ Works with time-series data', fontsize=9, ha='left')
ax_workflow.text(0.6, 0.9, '✓ Accounts for confounding by season', fontsize=9, ha='left')
ax_workflow.text(0.6, 0.6, '✓ Location-specific estimates', fontsize=9, ha='left')

# Limitations box
lim_box = FancyBboxPatch((6.5, 0.3), 5.5, 2.1,
                         boxstyle="round,pad=0.1",
                         edgecolor='orange', facecolor='#fff4e6', alpha=0.3, linewidth=1.5)
ax_workflow.add_patch(lim_box)
ax_workflow.text(9.25, 2.1, 'Limitations', fontsize=11, fontweight='bold', ha='center', color='darkorange')
ax_workflow.text(6.8, 1.8, '⚠ Choice of knots/df affects results', fontsize=9, ha='left')
ax_workflow.text(6.8, 1.5, '⚠ Assumes stationarity of ER function', fontsize=9, ha='left')
ax_workflow.text(6.8, 1.2, '⚠ Requires long time series', fontsize=9, ha='left')
ax_workflow.text(6.8, 0.9, '⚠ Computationally intensive', fontsize=9, ha='left')
ax_workflow.text(6.8, 0.6, '⚠ Model uncertainty propagation needed', fontsize=9, ha='left')

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "04_dlnm_methodology.svg", format='svg', bbox_inches='tight', dpi=300)
plt.savefig(OUTPUT_DIR / "04_dlnm_methodology.png", format='png', bbox_inches='tight', dpi=300)
print("DLNM methodology diagram saved!")
plt.show()
