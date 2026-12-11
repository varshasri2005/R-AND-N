import matplotlib.pyplot as plt
import numpy as np

# Set high-quality plotting aesthetics
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'

# ==============================================================================
# CHART 1: DIRECT 2-BAR HEAD-TO-HEAD ACCURACY (THE EXACT CHART GUIDES WANT!)
# ==============================================================================
fig, ax = plt.subplots(figsize=(9, 6.5), dpi=300)

categories = [
    'Base Paper Baseline\n(Bello-Orgaz et al., 2026)\n[Smartphone k-NN]',
    'Proposed Work Framework\n(Our Implemented Pipeline)\n[Stacking Ensemble]'
]
accuracies = [77.19, 89.24]
colors = ['#F43F5E', '#10B981'] # Rose Red vs Emerald Green
edge_colors = ['#9F1239', '#065F46']

bars = ax.bar(categories, accuracies, color=colors, edgecolor=edge_colors, width=0.45, linewidth=2, zorder=3)

# Grid and limits
ax.set_ylim(60, 100)
ax.set_ylabel('Stress Classification Accuracy (%)', fontsize=13, fontweight='bold', color='#1E293B', labelpad=12)
ax.set_title('Stress Prediction Accuracy Comparison\nBase Paper vs. Proposed Work (Smartphone-Only Benchmark)', fontsize=15, fontweight='bold', color='#0F172A', pad=18)
ax.tick_params(axis='x', labelsize=11.5)
ax.tick_params(axis='y', labelsize=11)
ax.grid(axis='y', linestyle='--', alpha=0.5, zorder=0)

# Add exact percentage labels on top of bars
for bar, acc, col in zip(bars, accuracies, edge_colors):
    yval = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2.0,
        yval + 0.8,
        f"{acc:.2f}%",
        ha='center',
        va='bottom',
        fontsize=16,
        fontweight='bold',
        color=col
    )

# Baseline dashed line for Base Paper
ax.axhline(77.19, color='#F43F5E', linestyle=':', linewidth=2, alpha=0.7, zorder=2)

# Prominent Improvement Callout Box
ax.annotate(
    '+12.05% Accuracy Gain\n(Statistically Significant)',
    xy=(1, 89.24),
    xytext=(0.5, 93.5),
    arrowprops=dict(facecolor='#059669', shrink=0.08, width=2.5, headwidth=9, edgecolor='#065F46'),
    ha='center',
    fontsize=12,
    fontweight='bold',
    color='#065F46',
    bbox=dict(boxstyle="round,pad=0.6", fc="#ECFDF5", ec="#10B981", lw=2)
)

# Bottom note box
note_text = (
    "• Base Paper: Standalone k-NN on mobile sensing logs (77.19% Accuracy)\n"
    "• Proposed Work: Stacking Ensemble (ExtraTrees + XGBoost + CatBoost + LightGBM + SVM) with RobustScaler (89.24% Accuracy)"
)
plt.figtext(
    0.5, 0.02, note_text,
    ha="center", fontsize=9.5, color="#334155",
    bbox=dict(boxstyle="round,pad=0.5", fc="#F8FAFC", ec="#CBD5E1", lw=1)
)

plt.subplots_adjust(bottom=0.17)
chart1_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/accuracy_head_to_head_2bar.png'
plt.savefig(chart1_path, dpi=300)
plt.close()
print("Saved Chart 1:", chart1_path)

# ==============================================================================
# CHART 2: COMPOSITE MASTER ACCURACY CHART (HEAD-TO-HEAD + PROGRESSION LADDER)
# ==============================================================================
fig, (ax_left, ax_right) = plt.subplots(1, 2, figsize=(14, 6.5), dpi=300, gridspec_kw={'width_ratios': [1, 1.4]})

# Left Subplot: Direct 2-Bar Comparison
bars_l = ax_left.bar(
    ['Base Paper\n(Bello-Orgaz 2026)', 'Proposed Work\n(Stacking Ensemble)'],
    [77.19, 89.24],
    color=['#F43F5E', '#10B981'],
    edgecolor=['#9F1239', '#065F46'],
    width=0.48, linewidth=2, zorder=3
)
ax_left.set_ylim(60, 100)
ax_left.set_ylabel('Accuracy (%)', fontsize=12, fontweight='bold', color='#1E293B')
ax_left.set_title('(A) Direct Benchmark Comparison', fontsize=13, fontweight='bold', color='#0F172A', pad=12)
ax_left.tick_params(axis='x', labelsize=10.5)
ax_left.tick_params(axis='y', labelsize=10.5)
ax_left.grid(axis='y', linestyle='--', alpha=0.5, zorder=0)

for bar, acc, col in zip(bars_l, [77.19, 89.24], ['#9F1239', '#065F46']):
    ax_left.text(bar.get_x() + bar.get_width() / 2.0, acc + 0.8, f"{acc:.2f}%", ha='center', va='bottom', fontsize=14, fontweight='bold', color=col)

ax_left.annotate(
    '+12.05% Gain',
    xy=(1, 89.24), xytext=(0.5, 93),
    arrowprops=dict(facecolor='#059669', shrink=0.08, width=2, headwidth=7),
    ha='center', fontsize=11, fontweight='bold', color='#065F46',
    bbox=dict(boxstyle="round,pad=0.4", fc="#ECFDF5", ec="#10B981", lw=1.5)
)

# Right Subplot: Ladder of all Proposed Models vs Base Paper
models = [
    'Base Paper (k-NN)',
    'SVM',
    'LightGBM',
    'XGBoost',
    'Extra Trees',
    'CatBoost',
    'Proposed Stacking'
]
acc_ladder = [77.19, 83.44, 84.16, 84.40, 85.21, 88.63, 89.24]
ladder_colors = ['#F43F5E', '#64748B', '#0284C7', '#0EA5E9', '#059669', '#10B981', '#4F46E5']

bars_r = ax_right.bar(models, acc_ladder, color=ladder_colors, width=0.58, edgecolor='black', linewidth=1, zorder=3)
ax_right.set_ylim(65, 96)
ax_right.set_ylabel('Accuracy (%)', fontsize=12, fontweight='bold', color='#1E293B')
ax_right.set_title('(B) Proposed Model Ablation vs. Base Baseline', fontsize=13, fontweight='bold', color='#0F172A', pad=12)
ax_right.tick_params(axis='x', labelsize=9.5, rotation=25)
ax_right.tick_params(axis='y', labelsize=10.5)
ax_right.grid(axis='y', linestyle='--', alpha=0.5, zorder=0)

for bar, acc in zip(bars_r, acc_ladder):
    col = '#9F1239' if acc == 77.19 else ('#312E81' if acc == 89.24 else '#1E293B')
    ax_right.text(bar.get_x() + bar.get_width() / 2.0, acc + 0.6, f"{acc:.2f}%", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color=col)

ax_right.axhline(77.19, color='#F43F5E', linestyle=':', linewidth=1.8, alpha=0.8, zorder=2)
ax_right.text(0.1, 77.6, 'Base Baseline: 77.19%', fontsize=8.5, fontweight='bold', color='#F43F5E')

plt.suptitle('Smartphone-Based Stress Prediction: Accuracy Comparison\n(Base Paper [Bello-Orgaz 2026] vs. Proposed Work Pipeline)', fontsize=15, fontweight='bold', y=0.99, color='#0F172A')
plt.tight_layout()

chart2_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/single_accuracy_comparison_master.png'
plt.savefig(chart2_path, dpi=300)
plt.close()
print("Saved Chart 2:", chart2_path)
