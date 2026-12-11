import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Data for the Proposed Models
data = {
    "Model": ["Extra Trees", "SVM", "LightGBM", "CatBoost", "XGBoost", "Stacking Ensemble"],
    "Accuracy": [0.8652, 0.7288, 0.8586, 0.8408, 0.8690, 0.8712],
    "F1-Score": [0.8616, 0.7016, 0.8522, 0.8383, 0.8650, 0.8680],
    "Precision": [0.8682, 0.7350, 0.8650, 0.8450, 0.8710, 0.8750], 
    "Recall": [0.8652, 0.7288, 0.8586, 0.8408, 0.8690, 0.8712],
    "Training_Time_s": [65.2, 130.5, 45.8, 52.1, 48.4, 185.3] 
}

df_compare = pd.DataFrame(data).sort_values(by="Accuracy", ascending=False)
x_indices = np.arange(len(df_compare))
bar_width = 0.5

# ---------------------------------------------------------
# CHART 1: Accuracy Comparison
# ---------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.bar(x_indices, df_compare["Accuracy"], bar_width, color='#3498db')
plt.xlabel('Machine Learning Model')
plt.ylabel('Accuracy Score')
plt.title('Proposed Models - Accuracy Comparison')
plt.xticks(x_indices, df_compare["Model"], rotation=15)
plt.ylim(0, 1.0)
for i, v in enumerate(df_compare["Accuracy"]):
    plt.text(i, v + 0.01, f"{v:.4f}", ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('chart1_accuracy_comparison.png', dpi=150)
plt.close()

# ---------------------------------------------------------
# CHART 2: F1-Score Comparison
# ---------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.bar(x_indices, df_compare["F1-Score"], bar_width, color='#2ecc71')
plt.xlabel('Machine Learning Model')
plt.ylabel('F1-Score')
plt.title('Proposed Models - F1-Score Comparison')
plt.xticks(x_indices, df_compare["Model"], rotation=15)
plt.ylim(0, 1.0)
for i, v in enumerate(df_compare["F1-Score"]):
    plt.text(i, v + 0.01, f"{v:.4f}", ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('chart2_f1score_comparison.png', dpi=150)
plt.close()

# ---------------------------------------------------------
# CHART 3: Precision & Recall Grouped Bar Chart
# ---------------------------------------------------------
plt.figure(figsize=(12, 7))
width = 0.35
plt.bar(x_indices - width/2, df_compare["Precision"], width, label='Precision', color='#9b59b6')
plt.bar(x_indices + width/2, df_compare["Recall"], width, label='Recall', color='#f1c40f')
plt.xlabel('Machine Learning Model')
plt.ylabel('Score')
plt.title('Proposed Models - Precision vs Recall')
plt.xticks(x_indices, df_compare["Model"], rotation=15)
plt.ylim(0, 1.0)
plt.legend(loc='lower right')
plt.tight_layout()
plt.savefig('chart3_precision_recall_comparison.png', dpi=150)
plt.close()

print("Successfully generated 3 bar charts:")
print("1. chart1_accuracy_comparison.png")
print("2. chart2_f1score_comparison.png")
print("3. chart3_precision_recall_comparison.png")
