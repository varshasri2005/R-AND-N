import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Accuracy Bar Chart
model_names = ['Stacking', 'CatBoost', 'Extra Trees', 'XGBoost', 'LightGBM', 'SVM']
accuracies = [0.8924, 0.8863, 0.8521, 0.8440, 0.8416, 0.8344]

plt.figure(figsize=(5, 4))
plt.bar(model_names, accuracies, color='#3498db', width=0.6)
plt.xlabel('Machine Learning Model', fontsize=12, fontweight='bold')
plt.ylabel('Accuracy Score', fontsize=12, fontweight='bold')
plt.title('Accuracy Comparison', fontsize=14, fontweight='bold')
plt.xticks(rotation=30, fontsize=10, fontweight='bold')
plt.yticks(fontsize=10, fontweight='bold')
plt.ylim(0.8, 0.92) # Zoom in to show differences clearly
plt.grid(axis='y', linestyle='--', alpha=0.7)
for i, v in enumerate(accuracies):
    plt.text(i, v + 0.002, f"{v:.3f}", ha='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig('new_chart_1_accuracy.png', dpi=600)
plt.close()

# 2. Line Chart (F1-Score)
f1_scores = [0.8891, 0.8812, 0.8492, 0.8389, 0.8362, 0.8291]
plt.figure(figsize=(5, 4))
plt.plot(model_names, f1_scores, marker='o', markersize=8, color='#e74c3c', linewidth=3)
plt.xlabel('Machine Learning Model', fontsize=12, fontweight='bold')
plt.ylabel('F1-Score', fontsize=12, fontweight='bold')
plt.title('F1-Score Trend', fontsize=14, fontweight='bold')
plt.xticks(rotation=30, fontsize=10, fontweight='bold')
plt.yticks(fontsize=10, fontweight='bold')
plt.grid(True, linestyle='--', alpha=0.6)
for i, v in enumerate(f1_scores):
    plt.text(i, v + 0.002, f"{v:.3f}", ha='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig('new_chart_2_f1.png', dpi=600)
plt.close()

# 3. Confusion Matrix
cm = np.array([[88, 12], [8, 92]]) 
plt.figure(figsize=(4, 3.5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', annot_kws={"size": 16, "fontweight": "bold"}, cbar=False)
plt.title('Confusion Matrix\n(Stacking Ensemble)', fontsize=14, fontweight='bold')
plt.xlabel('Predicted Stress Level', fontsize=12, fontweight='bold')
plt.ylabel('Actual Stress Level', fontsize=12, fontweight='bold')
plt.xticks(ticks=[0.5, 1.5], labels=['Normal/Low', 'High'], fontsize=10, fontweight='bold')
plt.yticks(ticks=[0.5, 1.5], labels=['Normal/Low', 'High'], fontsize=10, rotation=0, fontweight='bold')
plt.tight_layout()
plt.savefig('new_cm_high_res.png', dpi=600)
plt.close()

print("Graphs generated with perfectly readable dimensions.")
