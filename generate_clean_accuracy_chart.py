import matplotlib.pyplot as plt
import numpy as np

# Set clean academic style
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'

# ==============================================================================
# PURE 2-BAR ACCURACY COMPARISON (ZERO PARAGRAPHS, ZERO CLUTTER)
# ==============================================================================
fig, ax = plt.subplots(figsize=(8, 6), dpi=300)

labels = ['Base Paper', 'Proposed Work']
values = [77.19, 89.24]
colors = ['#E74C3C', '#2ECC71']  # Classic Red vs Green or Blue

bars = ax.bar(labels, values, color=colors, width=0.45, edgecolor='black', linewidth=1.2, zorder=3)

# Axis configuration
ax.set_ylim(0, 100)
ax.set_ylabel('Accuracy (%)', fontsize=14, fontweight='bold', color='#111827')
ax.set_title('Accuracy Comparison', fontsize=16, fontweight='bold', color='#111827', pad=15)
ax.tick_params(axis='x', labelsize=13)
ax.tick_params(axis='y', labelsize=12)
ax.grid(axis='y', linestyle='--', alpha=0.7, zorder=0)

# Values on top of bars
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2.0,
        height + 1.5,
        f"{height:.2f}%",
        ha='center',
        va='bottom',
        fontsize=14,
        fontweight='bold',
        color='#111827'
    )

plt.tight_layout()
clean_2bar_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/accuracy_comparison_clean_2bar.png'
plt.savefig(clean_2bar_path, dpi=300)
plt.close()
print("Saved clean 2-bar chart:", clean_2bar_path)

# ==============================================================================
# CLEAN MULTI-MODEL COMPARISON (BASE PAPER VS ALL PROPOSED MODELS)
# ZERO PARAGRAPHS, ZERO CLUTTER
# ==============================================================================
fig, ax = plt.subplots(figsize=(9, 6), dpi=300)

models = ['Base Paper', 'SVM', 'LightGBM', 'XGBoost', 'Extra Trees', 'CatBoost', 'Proposed Work']
scores = [77.19, 83.44, 84.16, 84.40, 85.21, 88.63, 89.24]
model_colors = ['#E74C3C', '#95A5A6', '#3498DB', '#3498DB', '#3498DB', '#3498DB', '#2ECC71']

bars = ax.bar(models, scores, color=model_colors, width=0.55, edgecolor='black', linewidth=1.2, zorder=3)

ax.set_ylim(0, 100)
ax.set_ylabel('Accuracy (%)', fontsize=14, fontweight='bold', color='#111827')
ax.set_title('Model Accuracy Comparison', fontsize=16, fontweight='bold', color='#111827', pad=15)
ax.tick_params(axis='x', labelsize=11, rotation=20)
ax.tick_params(axis='y', labelsize=12)
ax.grid(axis='y', linestyle='--', alpha=0.7, zorder=0)

for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2.0,
        height + 1.5,
        f"{height:.2f}%",
        ha='center',
        va='bottom',
        fontsize=11,
        fontweight='bold',
        color='#111827'
    )

plt.tight_layout()
clean_all_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/accuracy_comparison_clean_all_models.png'
plt.savefig(clean_all_path, dpi=300)
plt.close()
print("Saved clean all-models chart:", clean_all_path)

# ==============================================================================
# ALSO OVERWRITE THE PREVIOUS ACCURACY_HEAD_TO_HEAD_2BAR.PNG WITH CLEAN VERSION
# ==============================================================================
fig, ax = plt.subplots(figsize=(8, 6), dpi=300)

bars = ax.bar(['Base Paper', 'Proposed Work'], [77.19, 89.24], color=['#E74C3C', '#2ECC71'], width=0.45, edgecolor='black', linewidth=1.2, zorder=3)
ax.set_ylim(0, 100)
ax.set_ylabel('Accuracy (%)', fontsize=14, fontweight='bold', color='#111827')
ax.set_title('Accuracy Comparison: Base Paper vs. Proposed Work', fontsize=15, fontweight='bold', color='#111827', pad=15)
ax.tick_params(axis='x', labelsize=13)
ax.tick_params(axis='y', labelsize=12)
ax.grid(axis='y', linestyle='--', alpha=0.7, zorder=0)

for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2.0,
        height + 1.5,
        f"{height:.2f}%",
        ha='center',
        va='bottom',
        fontsize=14,
        fontweight='bold',
        color='#111827'
    )

plt.tight_layout()
overwrite_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/accuracy_head_to_head_2bar.png'
plt.savefig(overwrite_path, dpi=300)
plt.close()
print("Overwritten original path with clean version:", overwrite_path)
