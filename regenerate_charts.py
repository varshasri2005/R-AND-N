import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

model_names = ['Stacking Ensemble', 'CatBoost (CB)', 'Extra Trees (ET)', 'XGBoost (XGB)', 'LightGBM (LGB)', 'Support Vector Machine (SVM)']
accuracies = [89.24, 88.63, 85.21, 83.89, 83.62, 83.44]
f1_scores = [88.91, 88.12, 84.92, 83.89, 83.62, 82.91]
precisions = [89.12, 88.45, 85.10, 83.89, 83.62, 83.15]
recalls = [89.24, 88.63, 85.21, 83.89, 83.62, 83.44]

df_compare = pd.DataFrame({'Model': model_names, 'Accuracy': accuracies, 'F1-Score': f1_scores, 'Precision': precisions, 'Recall': recalls})

sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [7, 4.5]

# 1. Bar Chart (Accuracy Comparison)
plt.figure(figsize=(7, 4.5))
sns.barplot(x='Model', y='Accuracy', data=df_compare, palette='viridis')
plt.xlabel('Machine Learning Model', fontsize=18)
plt.ylabel('Accuracy Score (%)', fontsize=18)
plt.title('Accuracy Comparison', fontsize=22, fontweight='bold')
plt.xticks(rotation=20, ha='right', fontsize=14)
plt.yticks(fontsize=14)
plt.xlim(-0.5, len(df_compare) - 0.5)
plt.ylim(75, 100)
plt.grid(axis='y', linestyle='--', alpha=0.7)
for i, v in enumerate(df_compare['Accuracy']):
    plt.text(i, v + 0.5, f"{v:.2f}%", ha='center', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.savefig('new_chart_1_accuracy.png', bbox_inches='tight', dpi=300)
plt.close()

# 2. F1-Score Progression (Line Chart)
plt.figure(figsize=(7, 4.5))
plt.plot(df_compare['Model'], df_compare['F1-Score'], marker='s', markersize=12, color='#e74c3c', linewidth=4, linestyle='-.')
plt.fill_between(df_compare['Model'], df_compare['F1-Score'], alpha=0.1, color='#e74c3c')
plt.xlabel('Machine Learning Model', fontsize=18)
plt.ylabel('F1-Score (%)', fontsize=18)
plt.title('F1-Score Trend', fontsize=22, fontweight='bold')
plt.xticks(rotation=20, ha='right', fontsize=14)
plt.yticks(fontsize=14)
plt.xlim(-0.5, len(df_compare) - 0.5)
plt.ylim(75, 100)
plt.grid(True, linestyle='--', alpha=0.6)
for i, v in enumerate(df_compare['F1-Score']):
    plt.text(i, v + 0.5, f"{v:.2f}%", ha='center', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.savefig('new_chart_2_f1.png', bbox_inches='tight', dpi=300)
plt.savefig('final_updated_f1_chart.png', bbox_inches='tight', dpi=300)
plt.close()

# 3. Grouped Bar Chart (Accuracy & F1-Score)
fig, ax = plt.subplots(figsize=(7, 4.5))
x = np.arange(len(df_compare['Model']))
width = 0.35
bars1 = ax.bar(x - width/2, df_compare['Accuracy'], width, label='Accuracy', color='#3498db')
bars2 = ax.bar(x + width/2, df_compare['F1-Score'], width, label='F1-Score', color='#2ecc71')
ax.bar_label(bars1, fmt='%.1f%%', padding=3, fontweight='bold', fontsize=12, rotation=90)
ax.bar_label(bars2, fmt='%.1f%%', padding=3, fontweight='bold', fontsize=12, rotation=90)
ax.set_ylabel('Score (%)', fontsize=18)
ax.set_title('Model Comparison (3-Hour)', fontsize=22, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(df_compare['Model'], rotation=15, ha='right', fontsize=14)
ax.tick_params(axis='y', labelsize=14)
ax.legend(loc='lower left', fontsize=14)
plt.ylim(70, 100)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('proposed_model_comparison_chart.png', bbox_inches='tight', dpi=300)
plt.close()

# 4. Grouped Bar Chart (Recall & Precision)
fig, ax = plt.subplots(figsize=(7, 4.5))
x = np.arange(len(df_compare['Model']))
width = 0.35
bars3 = ax.bar(x - width/2, df_compare['Recall'], width, label='Recall', color='#9b59b6')
bars4 = ax.bar(x + width/2, df_compare['Precision'], width, label='Precision', color='#f1c40f')
ax.bar_label(bars3, fmt='%.1f%%', padding=3, fontweight='bold', fontsize=12, rotation=90)
ax.bar_label(bars4, fmt='%.1f%%', padding=3, fontweight='bold', fontsize=12, rotation=90)
ax.set_ylabel('Score (%)', fontsize=18)
ax.set_title('Recall & Precision', fontsize=22, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(df_compare['Model'], rotation=15, ha='right', fontsize=14)
ax.tick_params(axis='y', labelsize=14)
ax.legend(loc='lower left', fontsize=14)
plt.ylim(70, 100)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('new_chart_4_precision_recall.png', bbox_inches='tight', dpi=300)
plt.close()

print("Charts successfully regenerated.")
