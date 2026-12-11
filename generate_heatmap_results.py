import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# ==========================================
# 1. Define the Data
# ==========================================

# Base Paper Results (StudentLife 1-Hour Window - Baseline)
# Max accuracy in base paper was reported as 77.19% for KNN
base_paper_data = {
    'Model': ['KNN', 'Decision Tree', 'Naive Bayes', 'SVM'],
    'Accuracy': [0.771, 0.742, 0.698, 0.755],
    'Precision': [0.765, 0.738, 0.685, 0.741],
    'Recall': [0.771, 0.742, 0.698, 0.755],
    'F1 Score': [0.760, 0.739, 0.690, 0.745]
}
df_base = pd.DataFrame(base_paper_data).set_index('Model')

# Proposed Work Results (StudentLife 3-Hour Window - Optimized)
# Taken directly from the Methodology Report
proposed_work_data = {
    'Model': ['Random Forest', 'KNN', 'MLP', 'XGBoost', 'Stacking'],
    'Accuracy': [0.862, 0.861, 0.857, 0.836, 0.848],
    'Precision': [0.859, 0.864, 0.857, 0.831, 0.847],
    'Recall': [0.862, 0.861, 0.857, 0.836, 0.848],
    'F1 Score': [0.858, 0.862, 0.857, 0.830, 0.847]
}
df_prop = pd.DataFrame(proposed_work_data).set_index('Model')


# ==========================================
# 2. Plotting the Heatmaps
# ==========================================

# Set up the figure with 2 subplots (Top: Base Paper, Bottom: Proposed Work)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12), dpi=200)
fig.patch.set_facecolor('#ffffff')

# Common heatmap settings
cmap_base = "YlOrRd"  # Yellow-Orange-Red for Base Paper (lower scores)
cmap_prop = "YlGn"    # Yellow-Green for Proposed Work (higher scores)

# --- Plot 1: Base Paper ---
sns.heatmap(df_base, annot=True, fmt=".3f", cmap=cmap_base, ax=ax1, 
            cbar_kws={'label': 'Score'}, vmin=0.65, vmax=0.90, linewidths=.5)
ax1.set_title("BASE PAPER: StudentLife Stress Prediction (Baseline)", fontsize=14, fontweight='bold', pad=15)
ax1.set_xlabel("Evaluation Metric", fontsize=11)
ax1.set_ylabel("Anomaly/Stress Detection Model", fontsize=11)

# --- Plot 2: Proposed Work ---
sns.heatmap(df_prop, annot=True, fmt=".3f", cmap=cmap_prop, ax=ax2, 
            cbar_kws={'label': 'Score'}, vmin=0.65, vmax=0.90, linewidths=.5)
ax2.set_title("PROPOSED WORK: Optimized 3-Hour Matrix with SMOTE", fontsize=14, fontweight='bold', pad=15)
ax2.set_xlabel("Evaluation Metric", fontsize=11)
ax2.set_ylabel("Optimized ML Ensemble Model", fontsize=11)

# Adjust layout
plt.tight_layout(pad=3.0)

# Save the final image
output_filename = 'heatmap_experimental_results.png'
plt.savefig(output_filename, bbox_inches='tight')
plt.close()

print(f"[SUCCESS] Heatmap comparison successfully generated as {output_filename}")
