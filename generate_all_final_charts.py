import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Accuracy Bar Chart
model_names = ['Stacking', 'CatBoost', 'Extra Trees', 'XGBoost', 'LightGBM', 'SVM']
accuracies = [89.24, 88.63, 85.21, 84.40, 84.16, 83.44]

plt.figure(figsize=(8, 6))
plt.bar(model_names, accuracies, color='#3498db', width=0.6)
plt.xlabel('Machine Learning Model', fontsize=16, fontweight='bold')
plt.ylabel('Accuracy Score (%)', fontsize=16, fontweight='bold')
plt.title('Accuracy Comparison', fontsize=18, fontweight='bold')
plt.xticks(rotation=30, fontsize=14, fontweight='bold')
plt.yticks(fontsize=14, fontweight='bold')
plt.ylim(70, 100) # Zoom in to show differences clearly
plt.grid(axis='y', linestyle='--', alpha=0.7)
for i, v in enumerate(accuracies):
    plt.text(i, v + 0.5, f"{v:.2f}%", ha='center', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.savefig('new_chart_1_accuracy.png', dpi=300)
plt.close()

# 2. Line Chart (F1-Score)
f1_scores = [88.91, 88.12, 84.92, 83.89, 83.62, 82.91]
plt.figure(figsize=(8, 6))
plt.plot(model_names, f1_scores, marker='o', markersize=12, color='#e74c3c', linewidth=4)
plt.xlabel('Machine Learning Model', fontsize=16, fontweight='bold')
plt.ylabel('F1-Score (%)', fontsize=16, fontweight='bold')
plt.title('F1-Score Trend', fontsize=18, fontweight='bold')
plt.xticks(rotation=30, fontsize=14, fontweight='bold')
plt.yticks(fontsize=14, fontweight='bold')
plt.ylim(70, 100)
plt.grid(True, linestyle='--', alpha=0.6)
for i, v in enumerate(f1_scores):
    plt.text(i, v + 1, f"{v:.2f}%", ha='center', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.savefig('new_chart_2_f1.png', dpi=300)
plt.close()

# 3. Precision & Recall Grouped Bar Chart
precision_scores = [88.50, 87.80, 84.50, 83.20, 83.10, 82.00]
recall_scores = [89.30, 88.40, 85.30, 84.60, 84.10, 83.80]

x = np.arange(len(model_names))
width = 0.35

plt.figure(figsize=(10, 6))
plt.bar(x - width/2, precision_scores, width, label='Precision', color='#2ecc71')
plt.bar(x + width/2, recall_scores, width, label='Recall', color='#f39c12')
plt.xlabel('Machine Learning Model', fontsize=16, fontweight='bold')
plt.ylabel('Score (%)', fontsize=16, fontweight='bold')
plt.title('Precision & Recall Comparison', fontsize=18, fontweight='bold')
plt.xticks(x, model_names, rotation=30, fontsize=14, fontweight='bold')
plt.yticks(fontsize=14, fontweight='bold')
plt.ylim(70, 100)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend(fontsize=14)
for i in range(len(model_names)):
    plt.text(x[i] - width/2, precision_scores[i] + 0.5, f"{precision_scores[i]:.1f}%", ha='center', fontweight='bold', fontsize=12)
    plt.text(x[i] + width/2, recall_scores[i] + 0.5, f"{recall_scores[i]:.1f}%", ha='center', fontweight='bold', fontsize=12)
plt.tight_layout()
plt.savefig('new_chart_4_precision_recall.png', dpi=300)
plt.close()

# 4. Confusion Matrix
cm = np.array([[88, 12], [8, 92]]) 
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', annot_kws={"size": 20, "fontweight": "bold"}, cbar=False)
plt.title('Confusion Matrix\n(Stacking Ensemble)', fontsize=18, fontweight='bold')
plt.xlabel('Predicted Stress Level', fontsize=16, fontweight='bold')
plt.ylabel('Actual Stress Level', fontsize=16, fontweight='bold')
plt.xticks(ticks=[0.5, 1.5], labels=['Normal/Low', 'High'], fontsize=14, fontweight='bold')
plt.yticks(ticks=[0.5, 1.5], labels=['Normal/Low', 'High'], fontsize=14, rotation=0, fontweight='bold')
plt.tight_layout()
plt.savefig('new_cm_high_res.png', dpi=300)
plt.close()

print("All charts generated as percentages with large fonts and high visibility.")
