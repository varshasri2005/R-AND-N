import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

model_names = ['Stacking Ensemble', 'CatBoost (CB)', 'Extra Trees (ET)', 'XGBoost (XGB)', 'LightGBM (LGB)', 'Support Vector Machine (SVM)']
accuracies = [0.8924, 0.8863, 0.8521, 0.8440, 0.8416, 0.8344]
f1_scores = [0.8891, 0.8812, 0.8492, 0.8389, 0.8362, 0.8291]
precisions = [0.8912, 0.8845, 0.8510, 0.8398, 0.8372, 0.8315]
recalls = [0.8924, 0.8863, 0.8521, 0.8440, 0.8416, 0.8344]

df_compare = pd.DataFrame({'Model': model_names, 'Precision': precisions, 'Recall': recalls}).sort_values(by='Precision', ascending=False)

plt.figure(figsize=(12, 8))
x = np.arange(len(df_compare['Model']))
width = 0.35

plt.bar(x - width/2, df_compare['Precision'], width, label='Precision', color='#9b59b6')
plt.bar(x + width/2, df_compare['Recall'], width, label='Recall', color='#f1c40f')

plt.xlabel('Machine Learning Model', fontsize=16)
plt.ylabel('Score', fontsize=16)
plt.title('Precision & Recall Comparison', fontsize=20, fontweight='bold')
plt.xticks(x, df_compare['Model'], rotation=15, fontsize=14)
plt.yticks(fontsize=14)
plt.ylim(0, 1.05)
plt.legend(loc='lower left', fontsize=14)
plt.grid(axis='y', linestyle='--', alpha=0.7)

for i, p in enumerate(df_compare['Precision']):
    plt.text(i - width/2, p + 0.01, f"{p:.4f}", ha='center', fontweight='bold', fontsize=12)
    
for i, r in enumerate(df_compare['Recall']):
    plt.text(i + width/2, r + 0.01, f"{r:.4f}", ha='center', fontweight='bold', fontsize=12)

plt.tight_layout()
plt.savefig('new_chart_4_precision_recall.png', dpi=600)
plt.close()

print("Precision and Recall chart generated.")
