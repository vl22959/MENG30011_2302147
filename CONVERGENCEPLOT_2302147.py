import numpy as np
import matplotlib.pyplot as plt

# ============================================================================
# CONVERGENCE STUDY - VON MISES STRESS vs ELEMENT SIZE

# Data from Task 2 - EXACT VALUES FROM YOUR SCREENSHOT
element_sizes = np.array([8, 5, 3, 2])  # mm
max_von_mises = np.array([129.6, 129.7, 128.9, 127.9])  # MPa (CORRECTED: 127.9 not 127.2)
SF_values = np.array([2.739197531, 2.737085582, 2.754072925, 2.775605942])  # Full precision

# Material properties
yield_strength = 355  # MPa
safety_factor_required = 3.0

# Calculate convergence metrics - CORRECTED FORMULA
stress_change = np.diff(max_von_mises)
# Percentage change: (change / previous_value) * 100
percent_change = (stress_change / max_von_mises[:-1]) * 100

# ============================================================================
# PRINT CONVERGENCE DATA

print("="*100)
print("MESH CONVERGENCE STUDY - LIFTING LUG ANALYSIS")
print("="*100)

print("\nConvergence Data:")
print("-"*100)
print(f"{'Mesh':<15} {'Element Size':<15} {'Max σ_VM':<15} {'SF':<20} {'Stress change (MPa)':<20} {'% CHANGE':<15}")
print("-"*100)
print(f"{'COARSE':<15} {element_sizes[0]:<15.0f} {max_von_mises[0]:<15.1f} {SF_values[0]:<20.9f} {'BASELINE':<20} {'BASELINE':<15}")
for i in range(1, len(element_sizes)):
    mesh_name = ['MEDIUM', 'FINE', 'VERY FINE'][i-1]
    print(f"{mesh_name:<15} {element_sizes[i]:<15.0f} {max_von_mises[i]:<15.1f} {SF_values[i]:<20.9f} {stress_change[i-1]:+7.1f}{'':<12} {percent_change[i-1]:+.10f}")
print("-"*100)

# ============================================================================
# STRESS CONVERGENCE TABLE

total_change = max_von_mises[-1] - max_von_mises[0]
total_change_pct = (total_change / max_von_mises[0]) * 100

print("\n" + "="*100)
print("STRESS CONVERGENCE TABLE")
print("="*100)
print(f"{'Mesh Transition':<30} {'Stress Change (MPa)':<30} {'Percentage Change':<30}")
print("-"*100)
for i in range(len(element_sizes)-1):
    transition = f"{element_sizes[i]:.0f}mm -> {element_sizes[i+1]:.0f}mm"
    change_mpa = stress_change[i]
    change_pct = percent_change[i]
    print(f"{transition:<30} {change_mpa:+7.1f}{'':<22} {change_pct:+.10f}")
print("-"*100)
print(f"{'Total (8mm -> 2mm)':<30} {total_change:+7.1f}{'':<22} {total_change_pct:+.10f}")
print("="*100)

# ============================================================================
# CREATE PROFESSIONAL CONVERGENCE PLOT

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# --------------------------------------------------------------------------
# PLOT 1: Von Mises Stress vs Element Size

# Calculate reference stress
required_max_stress = yield_strength / safety_factor_required

# Plot data points with larger markers
ax1.plot(element_sizes, max_von_mises, 'o-', color='#2E86AB', 
         linewidth=2.5, markersize=12, markerfacecolor='#2E86AB', 
         markeredgewidth=2, markeredgecolor='white', label='ABAQUS Results', zorder=5)

# Add value labels on points
mesh_names = ['Coarse', 'Medium', 'Fine', 'Very Fine']
for i, (size, stress) in enumerate(zip(element_sizes, max_von_mises)):
    ax1.annotate(f'{stress:.1f} MPa\n({mesh_names[i]})', 
                xy=(size, stress), 
                xytext=(0, 15),
                textcoords='offset points',
                ha='center',
                fontsize=10,
                fontweight='bold',
                color='#2E86AB',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='white', 
                         edgecolor='#2E86AB', alpha=0.9))

# Color coordination - Safe and Unsafe regions
ax1.fill_between([1.5, 9], 0, required_max_stress, 
                alpha=0.15, color='green', zorder=1)
ax1.fill_between([1.5, 9], required_max_stress, yield_strength, 
                alpha=0.15, color='yellow', zorder=1)
ax1.fill_between([1.5, 9], yield_strength, 400, 
                alpha=0.15, color='red', zorder=1)

# Add reference lines
ax1.axhline(y=required_max_stress, color='orange', linestyle=':', linewidth=2.5, 
           label=f'Max Allowable (SF={safety_factor_required}): {required_max_stress:.1f} MPa', 
           alpha=0.8, zorder=3)

ax1.axhline(y=yield_strength, color='red', linestyle='--', linewidth=2.5, 
           label=f'Yield Strength ({yield_strength} MPa)', alpha=0.8, zorder=3)

# Create custom legend entries for regions
from matplotlib.patches import Patch
legend_elements_stress = [
    Patch(facecolor='green', alpha=0.15, edgecolor='darkgreen', linewidth=1.5, label='Safe Region (SF ≥ 3.0)'),
    Patch(facecolor='yellow', alpha=0.15, edgecolor='orange', linewidth=1.5, label='Warning Region (2.0 < SF < 3.0)'),
    Patch(facecolor='red', alpha=0.15, edgecolor='darkred', linewidth=1.5, label='Unsafe Region (SF < 2.0)')
]

# Graph format
ax1.set_xlabel('Element Size (mm)', fontsize=13, fontweight='bold')
ax1.set_ylabel('Maximum von Mises Stress (MPa)', fontsize=13, fontweight='bold')
ax1.set_title('Mesh Convergence Study\nMax von Mises Stress vs Element Size', 
             fontsize=14, fontweight='bold', pad=20)
ax1.grid(True, alpha=0.3, linestyle='--', linewidth=0.8)

# Combine plot lines and region patches for legend
line_elements_stress = [
    plt.Line2D([0], [0], color='#2E86AB', linewidth=2.5, marker='o', markersize=10, label='ABAQUS Results'),
    plt.Line2D([0], [0], color='red', linewidth=2.5, linestyle='--', label=f'Yield Strength ({yield_strength} MPa)'),
    plt.Line2D([0], [0], color='orange', linewidth=2.5, linestyle=':', label=f'Max Allowable (SF=3.0): {required_max_stress:.1f} MPa')
]
all_elements_stress = line_elements_stress + legend_elements_stress

ax1.legend(handles=all_elements_stress, loc='upper right', fontsize=9.5, framealpha=0.95)
ax1.set_xlim(1.5, 8.5)
ax1.set_ylim(100, 160)
ax1.invert_xaxis()  # Smaller elements on the right


# --------------------------------------------------------------------------
# PLOT 2: Safety Factor vs Element Size

# Plot SF
ax2.plot(element_sizes, SF_values, 's-', color='#A23B72', 
         linewidth=2.5, markersize=12, markerfacecolor='#A23B72', 
         markeredgewidth=2, markeredgecolor='white', label='Safety Factor', zorder=5)

# Add value labels
for i, (size, sf) in enumerate(zip(element_sizes, SF_values)):
    ax2.annotate(f'{sf:.3f}\n({mesh_names[i]})', 
                xy=(size, sf), 
                xytext=(0, 15),
                textcoords='offset points',
                ha='center',
                fontsize=10,
                fontweight='bold',
                color='#A23B72',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='white', 
                         edgecolor='#A23B72', alpha=0.9))

# Add required SF line
ax2.axhline(y=safety_factor_required, color='red', linestyle='--', linewidth=2.5, 
           label=f'Required SF = {safety_factor_required}', alpha=0.8, zorder=3)

# Color Coordination - Safe and Unsafe regions
ax2.fill_between([1.5, 8.5], 0, safety_factor_required, 
                alpha=0.15, color='red', zorder=1)
ax2.fill_between([1.5, 8.5], safety_factor_required, 3.5, 
                alpha=0.15, color='green', zorder=1)

# Create custom legend entries for regions
legend_elements_sf = [
    Patch(facecolor='red', alpha=0.15, edgecolor='darkred', linewidth=1.5, label='Unsafe Region (SF < 3.0)'),
    Patch(facecolor='green', alpha=0.15, edgecolor='darkgreen', linewidth=1.5, label='Safe Region (SF ≥ 3.0)')
]

# Graph format
ax2.set_xlabel('Element Size (mm)', fontsize=13, fontweight='bold')
ax2.set_ylabel('Safety Factor', fontsize=13, fontweight='bold')
ax2.set_title('Safety Factor vs Element Size\n(SF = Yield Strength / Max Stress)', 
             fontsize=14, fontweight='bold', pad=20)
ax2.grid(True, alpha=0.3, linestyle='--', linewidth=0.8)

# Combine plot lines and region patches for legend
line_elements_sf = [
    plt.Line2D([0], [0], color='#A23B72', linewidth=2.5, marker='s', markersize=10, label='ABAQUS Results'),
    plt.Line2D([0], [0], color='red', linewidth=2.5, linestyle='--', label=f'Required SF = {safety_factor_required}')
]
all_elements_sf = line_elements_sf + legend_elements_sf

ax2.legend(handles=all_elements_sf, loc='upper left', fontsize=9.5, framealpha=0.95)
ax2.set_xlim(1.5, 8.5)
ax2.set_ylim(2.5, 3.5)  # Expanded y-axis to show green region clearly
ax2.invert_xaxis()  # Smaller elements on the right


plt.tight_layout()
plt.savefig('Convergence_Study_Lifting_Lug.png', dpi=300, bbox_inches='tight')
print(f"\n✓ Plot saved as 'Convergence_Study_Lifting_Lug.png'")
plt.show()
