import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

model_names = ['Stacking Ensemble', 'CatBoost (CB)', 'Extra Trees (ET)', 'XGBoost (XGB)', 'LightGBM (LGB)', 'Support Vector Machine (SVM)']
accuracies = [0.8924, 0.8863, 0.8521, 0.8440, 0.8416, 0.8344]
f1_scores = [0.8891, 0.8812, 0.8492, 0.8389, 0.8362, 0.8291]
precisions = [0.8912, 0.8845, 0.8510, 0.8398, 0.8372, 0.8315]
recalls = [0.8924, 0.8863, 0.8521, 0.8440, 0.8416, 0.8344]

df_compare = pd.DataFrame({'Model': model_names, 'Accuracy': accuracies, 'F1-Score': f1_scores, 'Precision': precisions, 'Recall': recalls}).sort_values(by='Accuracy', ascending=False)

# 1. Bar Chart (Accuracy)
plt.figure(figsize=(12, 8))
plt.bar(df_compare['Model'], df_compare['Accuracy'], color='#3498db', width=0.5)
plt.xlabel('Machine Learning Model', fontsize=16)
plt.ylabel('Accuracy Score', fontsize=16)
plt.title('Accuracy Comparison (Bar Chart)', fontsize=20, fontweight='bold')
plt.xticks(rotation=15, fontsize=14)
plt.yticks(fontsize=14)
plt.ylim(0, 1.05)
plt.grid(axis='y', linestyle='--', alpha=0.7)
for i, v in enumerate(df_compare['Accuracy']):
    plt.text(i, v + 0.01, f"{v:.4f}", ha='center', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.savefig('new_chart_1_accuracy.png', dpi=600)
plt.close()

# 2. Line Chart (F1-Score)
plt.figure(figsize=(12, 8))
plt.plot(df_compare['Model'], df_compare['F1-Score'], marker='o', markersize=12, color='#e74c3c', linewidth=4)
plt.xlabel('Machine Learning Model', fontsize=16)
plt.ylabel('F1-Score', fontsize=16)
plt.title('F1-Score Trend (Line Chart)', fontsize=20, fontweight='bold')
plt.xticks(rotation=15, fontsize=14)
plt.yticks(fontsize=14)
plt.grid(True, linestyle='--', alpha=0.6)
for i, v in enumerate(df_compare['F1-Score']):
    plt.text(i, v + 0.015, f"{v:.4f}", ha='center', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.savefig('new_chart_2_f1.png', dpi=600)
plt.close()

# 3. Pie Chart (Relative Accuracy Representation)
plt.figure(figsize=(10, 10))
explode = [0.1 if i == 0 else 0 for i in range(len(df_compare))] # Explode the highest accuracy model
plt.pie(df_compare['Accuracy'], labels=df_compare['Model'], autopct='%1.1f%%', startangle=140, explode=explode, shadow=True, colors=plt.cm.Paired.colors, textprops={'fontsize': 14, 'fontweight': 'bold'})
plt.title('Relative Model Performance (Pie Chart)', fontweight='bold', fontsize=20)
plt.tight_layout()
plt.savefig('new_chart_3_pie.png', dpi=600)
plt.close()

print("New charts generated successfully.")
