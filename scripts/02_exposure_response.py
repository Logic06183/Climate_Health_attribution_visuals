"""
Exposure-Response Relationship Diagram for Heat and Mortality
Shows the typical non-linear J-shaped or U-shaped curve with lag effects
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Figures are written relative to this script, so the working directory does not matter.
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
from scipy.interpolate import UnivariateSpline

# Set up figure
fig = plt.figure(figsize=(16, 10), dpi=300)

# Create main grid
gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)

# ===== PANEL A: Temperature-Mortality Curve =====
ax1 = fig.add_subplot(gs[0, :])

# Generate synthetic exposure-response data (U-shaped curve)
temps = np.linspace(0, 40, 100)
# Create U-shaped relationship with MMT around 20-22°C
mmt = 21  # Minimum mortality temperature
rr_cold = 1 + 0.8 * np.exp(-0.15 * (temps - 5))
rr_heat = 1 + 0.05 * np.exp(0.18 * (temps - mmt))
rr = np.minimum(rr_cold, rr_heat)

# Add confidence intervals
ci_lower = rr * 0.85
ci_upper = rr * 1.15

# Plot
ax1.fill_between(temps, ci_lower, ci_upper, alpha=0.3, color='#1f77b4', label='95% CI')
ax1.plot(temps, rr, linewidth=3, color='#1f77b4', label='Relative Risk')
ax1.axhline(y=1, color='gray', linestyle='--', linewidth=1.5, alpha=0.5, label='Reference (RR=1)')
ax1.axvline(x=mmt, color='red', linestyle='--', linewidth=2, alpha=0.7, label=f'MMT = {mmt}°C')

# Shade extreme heat region
heat_threshold = 28
ax1.axvspan(heat_threshold, 40, alpha=0.15, color='red', label=f'Extreme Heat (>{heat_threshold}°C)')

# Annotations
ax1.annotate('Cold effects', xy=(5, 2.2), fontsize=12, ha='center',
             bbox=dict(boxstyle='round,pad=0.5', facecolor='lightblue', alpha=0.7))
ax1.annotate('Minimum Mortality\nTemperature (MMT)', xy=(mmt, 1.0), xytext=(15, 1.3),
             fontsize=11, ha='center', arrowprops=dict(arrowstyle='->', lw=2, color='red'))
ax1.annotate('Heat effects', xy=(35, 2.5), fontsize=12, ha='center',
             bbox=dict(boxstyle='round,pad=0.5', facecolor='#ffcccc', alpha=0.7))

ax1.set_xlabel('Daily Mean Temperature (°C)', fontsize=14, fontweight='bold')
ax1.set_ylabel('Relative Risk of Mortality', fontsize=14, fontweight='bold')
ax1.set_title('A. Temperature-Mortality Exposure-Response Relationship',
              fontsize=16, fontweight='bold', pad=20)
ax1.legend(loc='upper left', fontsize=11, framealpha=0.9)
ax1.grid(True, alpha=0.3)
ax1.set_ylim(0.8, 3.5)
ax1.set_xlim(0, 40)

# ===== PANEL B: Lag Structure =====
ax2 = fig.add_subplot(gs[1, 0])

# Lag days
lags = np.arange(0, 21)

# Heat effect - immediate with short lag
heat_effect = 1.5 * np.exp(-0.3 * lags)
heat_effect[heat_effect < 0.01] = 0

# Cold effect - delayed and longer lasting
cold_effect = 0.8 * np.exp(-0.1 * lags) * (1 + 0.5 * np.sin(lags / 5))
cold_effect[cold_effect < 0.01] = 0

ax2.bar(lags - 0.2, heat_effect, width=0.4, color='#d62728', alpha=0.7, label='Heat Effect')
ax2.bar(lags + 0.2, cold_effect, width=0.4, color='#1f77b4', alpha=0.7, label='Cold Effect')

ax2.set_xlabel('Lag (days)', fontsize=14, fontweight='bold')
ax2.set_ylabel('Relative Risk Contribution', fontsize=14, fontweight='bold')
ax2.set_title('B. Distributed Lag Structure', fontsize=16, fontweight='bold', pad=20)
ax2.legend(loc='upper right', fontsize=11)
ax2.grid(True, alpha=0.3, axis='y')
ax2.set_xlim(-1, 21)

# Add annotations
ax2.annotate('Immediate effect', xy=(1, 1.2), fontsize=10, ha='center',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#ffcccc', alpha=0.7))
ax2.annotate('Harvesting/\nDelayed effect', xy=(10, 0.4), fontsize=10, ha='center',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='lightblue', alpha=0.7))

# ===== PANEL C: 3D Surface Plot Concept =====
ax3 = fig.add_subplot(gs[1, 1], projection='3d')

# Create meshgrid for 3D surface
temp_range = np.linspace(0, 40, 50)
lag_range = np.linspace(0, 20, 50)
T, L = np.meshgrid(temp_range, lag_range)

# Create synthetic 3D exposure-lag-response surface
# Combine temperature effect and lag effect
temp_effect = 1 + 0.05 * np.exp(0.15 * (T - 21))
lag_effect = np.exp(-0.3 * L)
RR_surface = temp_effect * lag_effect

# Plot surface
surf = ax3.plot_surface(T, L, RR_surface, cmap='YlOrRd', alpha=0.8,
                        edgecolor='none', antialiased=True)

# Customize
ax3.set_xlabel('Temperature (°C)', fontsize=11, fontweight='bold', labelpad=8)
ax3.set_ylabel('Lag (days)', fontsize=11, fontweight='bold', labelpad=8)
ax3.set_zlabel('Relative Risk', fontsize=11, fontweight='bold', labelpad=8)
ax3.set_title('C. 3D Exposure-Lag-Response Surface', fontsize=16, fontweight='bold', pad=20)
ax3.view_init(elev=25, azim=135)

# Add colorbar
cbar = fig.colorbar(surf, ax=ax3, shrink=0.5, aspect=5)
cbar.set_label('Relative Risk', fontsize=10, fontweight='bold')

# Add overall title
fig.suptitle('Heat-Mortality Exposure-Response Relationships in DLNM Framework',
             fontsize=18, fontweight='bold', y=0.98)

# Add text box with key points
textstr = 'Key Features:\n' \
          '• Non-linear relationship (U-shaped or J-shaped)\n' \
          '• MMT varies by location and population\n' \
          '• Heat effects: immediate, short lag\n' \
          '• Cold effects: delayed, longer lag\n' \
          '• DLNM captures both dimensions simultaneously'

props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
fig.text(0.98, 0.02, textstr, fontsize=10, verticalalignment='bottom',
         horizontalalignment='right', bbox=props)

plt.savefig(OUTPUT_DIR / "02_exposure_response.svg", format='svg', bbox_inches='tight', dpi=300)
plt.savefig(OUTPUT_DIR / "02_exposure_response.png", format='png', bbox_inches='tight', dpi=300)
print("Exposure-response diagram saved!")
plt.show()
