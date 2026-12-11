import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Data based on previous charts for proposed models
models = ['Stacking Ensemble', 'CatBoost', 'Extra Trees', 'XGBoost', 'LightGBM', 'SVM']
metrics = ['Accuracy', 'Precision', 'Recall', 'F1 Score']

# Approximate scores based on previous charts
data = np.array([
    [0.8931, 0.8912, 0.8924, 0.8918],  # Stacking
    [0.8850, 0.8845, 0.8863, 0.8854],  # CatBoost
    [0.8530, 0.8510, 0.8521, 0.8515],  # Extra Trees
    [0.8420, 0.8398, 0.8440, 0.8419],  # XGBoost
    [0.8400, 0.8372, 0.8416, 0.8394],  # LightGBM
    [0.8320, 0.8315, 0.8344, 0.8329]   # SVM
])

df = pd.DataFrame(data, index=models, columns=metrics)

plt.figure(figsize=(10, 6))
sns.set(font_scale=1.2)

# Create the heatmap similar to the uploaded image
ax = sns.heatmap(df, annot=True, fmt=".3f", cmap="YlOrRd", 
                 linewidths=1, linecolor='white', 
                 cbar_kws={'label': 'Score'},
                 vmin=0.80, vmax=0.90)

plt.ylabel('Proposed ML Model', fontweight='bold')
plt.xlabel('Evaluation Metric', fontweight='bold')
plt.title('Performance Heatmap of Proposed Models', fontsize=16, fontweight='bold', pad=20)

plt.xticks(rotation=0)
plt.yticks(rotation=0)
plt.tight_layout()

# Save the figure
save_path = 'proposed_models_heatmap.png'
plt.savefig(save_path, dpi=300, bbox_inches='tight')
print(f"Heatmap saved successfully to {save_path}")
