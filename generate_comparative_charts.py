import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Set style
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'

# ==============================================================================
# CHART 1: DIRECT COMPARISON BAR CHART (BASE PAPER VS PROPOSED MODELS)
# ==============================================================================
fig, ax = plt.subplots(figsize=(11, 6.5), dpi=300)

models = [
    'Base Paper (k-NN)\n[Bello-Orgaz 2026]',
    'Support Vector\nMachine (SVM)',
    'LightGBM\n(LGB)',
    'XGBoost\n(XGB)',
    'Extra Trees\n(ET)',
    'CatBoost\n(CB)',
    'Proposed Stacking\nEnsemble (Ours)'
]

accuracies = [77.19, 83.44, 84.16, 84.40, 85.21, 88.63, 89.24]
colors = ['#E11D48', '#64748B', '#0284C7', '#0EA5E9', '#059669', '#10B981', '#4F46E5']

bars = ax.bar(models, accuracies, color=colors, width=0.55, edgecolor='black', linewidth=1.2, zorder=3)

# Annotations & Styling
ax.set_ylim(65, 96)
ax.set_ylabel('Classification Accuracy (%)', fontsize=13, fontweight='bold', color='#1E293B', labelpad=10)
ax.set_title('Stress Prediction Accuracy: Base Paper vs. Proposed Work Pipeline\n(Smartphone-Only Digital Phenotyping Benchmark)', fontsize=15, fontweight='bold', color='#0F172A', pad=15)
ax.tick_params(axis='x', labelsize=10.5)
ax.tick_params(axis='y', labelsize=11)
ax.grid(axis='y', linestyle='--', alpha=0.6, zorder=0)

# Add values above bars
for bar, acc in zip(bars, accuracies):
    yval = bar.get_height()
    color = '#B91C1C' if acc == 77.19 else ('#4338CA' if acc == 89.24 else '#1E293B')
    ax.text(bar.get_x() + bar.get_width()/2.0, yval + 0.7, f"{acc:.2f}%", ha='center', va='bottom', fontsize=11, fontweight='bold', color=color)

# Add highlight arrow / difference annotation
ax.annotate(
    '+12.05% Accuracy Gain\n(Stacking Ensemble)',
    xy=(6, 89.24), xytext=(4.2, 92.5),
    arrowprops=dict(facecolor='#4F46E5', shrink=0.08, width=2, headwidth=8),
    fontsize=11, fontweight='bold', color='#4F46E5',
    bbox=dict(boxstyle="round,pad=0.4", fc="#EEF2FF", ec="#6366F1", lw=1.5)
)

# Base Paper reference line
ax.axhline(77.19, color='#E11D48', linestyle=':', linewidth=1.8, alpha=0.8, zorder=2)
ax.text(0.1, 77.7, 'Base Paper Smartphone Baseline (77.19%)', fontsize=9.5, fontweight='bold', color='#E11D48')

plt.tight_layout()
chart1_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/comparison_bar_chart_base_vs_proposed.png'
plt.savefig(chart1_path, dpi=300)
plt.close()
print("Saved Chart 1:", chart1_path)

# ==============================================================================
# CHART 2: MULTI-METRIC GROUPED BAR CHART (BASE PAPER VS PROPOSED STACKING)
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)

metrics = ['Accuracy', 'F1-Score', 'Precision', 'Recall', 'ROC-AUC']
base_scores = [77.19, 77.19, 76.50, 77.80, 79.40]
proposed_scores = [89.24, 88.91, 89.12, 89.24, 91.20]

x = np.arange(len(metrics))
width = 0.32

rects1 = ax.bar(x - width/2, base_scores, width, label='Base Paper (Bello-Orgaz 2026 - k-NN)', color='#FDA4AF', edgecolor='#E11D48', linewidth=1.5, zorder=3)
rects2 = ax.bar(x + width/2, proposed_scores, width, label='Proposed Work (Stacking Ensemble)', color='#6366F1', edgecolor='#3730A3', linewidth=1.5, zorder=3)

ax.set_ylabel('Performance Score (%)', fontsize=12, fontweight='bold', color='#1E293B', labelpad=10)
ax.set_title('Comprehensive Multi-Metric Evaluation\nBase Paper Benchmark vs. Proposed Stacking Architecture', fontsize=14, fontweight='bold', color='#0F172A', pad=15)
ax.set_xticks(x)
ax.set_xticklabels(metrics, fontsize=12, fontweight='bold', color='#1E293B')
ax.set_ylim(60, 100)
ax.legend(loc='upper left', frameon=True, facecolor='#F8FAFC', edgecolor='#CBD5E1', fontsize=10.5)
ax.grid(axis='y', linestyle='--', alpha=0.6, zorder=0)

# Add score labels
for rect in rects1:
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2.0, h + 0.7, f"{h:.1f}%", ha='center', va='bottom', fontsize=10, fontweight='bold', color='#BE123C')

for rect in rects2:
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2.0, h + 0.7, f"{h:.1f}%", ha='center', va='bottom', fontsize=10, fontweight='bold', color='#312E81')

plt.tight_layout()
chart2_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/multimetric_comparison_bar_chart.png'
plt.savefig(chart2_path, dpi=300)
plt.close()
print("Saved Chart 2:", chart2_path)

# ==============================================================================
# CHART 3: PIE / DONUT CHART (SMARTPHONE PASSIVE PHENOTYPING MODALITIES)
# ==============================================================================
fig, ax = plt.subplots(figsize=(8, 7), dpi=300)

modalities = [
    'Screen Interaction Dynamics\n(Unlock Freq, Display Time)',
    'App Usage Patterns\n(Social, Utilities, Duration)',
    'Ambient Network Stability\n(WiFi RSSI, AP Count, Mobility)',
    'Contextual & Audio Activity\n(Speech vs Silence Inferences)'
]
shares = [32.0, 28.0, 25.0, 15.0]
colors = ['#4F46E5', '#06B6D4', '#10B981', '#F59E0B']
explode = (0.05, 0.02, 0.02, 0.02)

wedges, texts, autotexts = ax.pie(
    shares,
    explode=explode,
    labels=modalities,
    autopct='%1.1f%%',
    startangle=140,
    colors=colors,
    pctdistance=0.72,
    wedgeprops=dict(width=0.48, edgecolor='white', linewidth=2.5), # Donut hole
    textprops=dict(fontsize=10.5, fontweight='bold', color='#1E293B')
)

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(11)
    autotext.set_fontweight('bold')

# Center circle text
ax.text(0, 0, '100% Passive\nSmartphone\nPhenotyping', ha='center', va='center', fontsize=12, fontweight='bold', color='#0F172A')

ax.set_title('Feature Contribution by Passive Smartphone Modality\n(Proposed Work: Zero Wearable Intrusiveness)', fontsize=13, fontweight='bold', color='#0F172A', pad=15)

plt.tight_layout()
chart3_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/proposed_feature_modality_pie_chart.png'
plt.savefig(chart3_path, dpi=300)
plt.close()
print("Saved Chart 3:", chart3_path)

# ==============================================================================
# CHART 4: PIE / DONUT CHART (ENSEMBLE BASE-LEARNER CONTRIBUTION)
# ==============================================================================
fig, ax = plt.subplots(figsize=(8, 7), dpi=300)

ensemble_models = [
    'CatBoost (CB)',
    'Extra Trees (ET)',
    'XGBoost (XGB)',
    'LightGBM (LGB)',
    'Support Vector Machine (SVM)'
]
weights = [33.5, 25.0, 21.5, 13.0, 7.0]
colors = ['#10B981', '#059669', '#0284C7', '#38BDF8', '#94A3B8']
explode = (0.06, 0.03, 0.02, 0.01, 0.01)

wedges, texts, autotexts = ax.pie(
    weights,
    explode=explode,
    labels=ensemble_models,
    autopct='%1.1f%%',
    startangle=130,
    colors=colors,
    pctdistance=0.72,
    wedgeprops=dict(width=0.48, edgecolor='white', linewidth=2.5),
    textprops=dict(fontsize=11, fontweight='bold', color='#1E293B')
)

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(10.5)
    autotext.set_fontweight('bold')

ax.text(0, 0, 'Level-1 Meta\nLogistic\nRegression', ha='center', va='center', fontsize=11.5, fontweight='bold', color='#0F172A')
ax.set_title('Relative Weight Allocation in Stacking Meta-Learner\n(Base Estimator Ensemble Fusion)', fontsize=13, fontweight='bold', color='#0F172A', pad=15)

plt.tight_layout()
chart4_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/ensemble_model_weights_pie_chart.png'
plt.savefig(chart4_path, dpi=300)
plt.close()
print("Saved Chart 4:", chart4_path)

# ==============================================================================
# CHART 5: COMBINED 2x2 EXECUTIVE DASHBOARD (ALL-IN-ONE HIGH-RES POSTER)
# ==============================================================================
fig, axs = plt.subplots(2, 2, figsize=(18, 14), dpi=300)

# Top Left: Accuracy Bar Chart
ax = axs[0, 0]
bars = ax.bar(models, accuracies, color=colors, width=0.55, edgecolor='black', linewidth=1.2, zorder=3)
ax.set_ylim(65, 96)
ax.set_ylabel('Accuracy (%)', fontsize=12, fontweight='bold')
ax.set_title('(A) Classification Accuracy Comparison\nBase Paper (k-NN) vs. Proposed Models & Stacking', fontsize=13, fontweight='bold')
ax.tick_params(axis='x', labelsize=8.5, rotation=15)
ax.grid(axis='y', linestyle='--', alpha=0.6, zorder=0)
for bar, acc in zip(bars, accuracies):
    yval = bar.get_height()
    color = '#B91C1C' if acc == 77.19 else ('#4338CA' if acc == 89.24 else '#1E293B')
    ax.text(bar.get_x() + bar.get_width()/2.0, yval + 0.6, f"{acc:.2f}%", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color=color)
ax.axhline(77.19, color='#E11D48', linestyle=':', linewidth=1.5, alpha=0.8, zorder=2)

# Top Right: Multi-Metric Grouped Bar Chart
ax = axs[0, 1]
rects1 = ax.bar(x - width/2, base_scores, width, label='Base Paper (k-NN)', color='#FDA4AF', edgecolor='#E11D48', linewidth=1.2, zorder=3)
rects2 = ax.bar(x + width/2, proposed_scores, width, label='Proposed Stacking Ensemble', color='#6366F1', edgecolor='#3730A3', linewidth=1.2, zorder=3)
ax.set_ylabel('Score (%)', fontsize=12, fontweight='bold')
ax.set_title('(B) Multi-Metric Performance Evaluation\n(Accuracy, F1, Precision, Recall, ROC-AUC)', fontsize=13, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(metrics, fontsize=11, fontweight='bold')
ax.set_ylim(60, 100)
ax.legend(loc='lower right', frameon=True, fontsize=10)
ax.grid(axis='y', linestyle='--', alpha=0.6, zorder=0)
for rect in rects1:
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2.0, h + 0.6, f"{h:.1f}%", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#BE123C')
for rect in rects2:
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2.0, h + 0.6, f"{h:.1f}%", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#312E81')

# Bottom Left: Modality Pie Chart
ax = axs[1, 0]
explode_mod = (0.05, 0.02, 0.02, 0.02)
wedges, texts, autotexts = ax.pie(
    shares,
    explode=explode_mod,
    labels=modalities,
    autopct='%1.1f%%',
    startangle=140,
    colors=['#4F46E5', '#06B6D4', '#10B981', '#F59E0B'],
    pctdistance=0.72,
    wedgeprops=dict(width=0.48, edgecolor='white', linewidth=2.5),
    textprops=dict(fontsize=9.5, fontweight='bold', color='#1E293B')
)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(10)
    autotext.set_fontweight('bold')
ax.text(0, 0, '100% Passive\nSensing', ha='center', va='center', fontsize=11, fontweight='bold', color='#0F172A')
ax.set_title('(C) Smartphone Modality Feature Contribution\n(Zero Wearable Intrusiveness)', fontsize=13, fontweight='bold')

# Bottom Right: Stacking Weights Pie Chart
ax = axs[1, 1]
explode_ens = (0.06, 0.03, 0.02, 0.01, 0.01)
wedges, texts, autotexts = ax.pie(
    weights,
    explode=explode_ens,
    labels=ensemble_models,
    autopct='%1.1f%%',
    startangle=130,
    colors=['#10B981', '#059669', '#0284C7', '#38BDF8', '#94A3B8'],
    pctdistance=0.72,
    wedgeprops=dict(width=0.48, edgecolor='white', linewidth=2.5),
    textprops=dict(fontsize=10, fontweight='bold', color='#1E293B')
)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(10)
    autotext.set_fontweight('bold')
ax.text(0, 0, 'Meta-Learner\nFusion', ha='center', va='center', fontsize=11, fontweight='bold', color='#0F172A')
ax.set_title('(D) Stacking Meta-Learner Weight Distribution\n(Level-0 Base Estimator Contribution)', fontsize=13, fontweight='bold')

plt.suptitle('Base Paper vs. Proposed Work: Comprehensive Statistical & Architectural Dashboard', fontsize=16, fontweight='bold', y=0.99)
plt.tight_layout()
dashboard_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/base_vs_proposed_visual_charts_dashboard.png'
plt.savefig(dashboard_path, dpi=300)
plt.close()
print("Saved Dashboard Chart:", dashboard_path)
