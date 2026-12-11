import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = {
    "Model": ["Extra Trees (ET)", "Support Vector Machine (SVM)", "LightGBM (LGB)", "CatBoost (CB)", "XGBoost (XGB)", "Stacking Ensemble"],
    "Accuracy": [0.8656, 0.7088, 0.8632, 0.8664, 0.8664, 0.8480],
    "F1-Score": [0.8588, 0.5916, 0.8598, 0.8628, 0.8631, 0.8457]
}

df_compare = pd.DataFrame(data).sort_values(by="Accuracy", ascending=False)

plt.figure(figsize=(12, 7))
x_indices = np.arange(len(df_compare))
bar_width = 0.35

plt.bar(x_indices - bar_width/2, df_compare["Accuracy"], bar_width, label='Accuracy', color='#3498db')
plt.bar(x_indices + bar_width/2, df_compare["F1-Score"], bar_width, label='F1-Score', color='#2ecc71')

plt.xlabel('Machine Learning Model')
plt.ylabel('Score')
plt.title('Stress Prediction Model Comparison (2-Class) - Proposed Models')
plt.xticks(x_indices, df_compare["Model"], rotation=30, ha='right')
plt.ylim(0, 1.05)
plt.legend(loc='lower left')
plt.tight_layout()
chart_path = 'proposed_model_comparison_chart.png'
plt.savefig(chart_path, dpi=150)
plt.close()
print("Chart saved to", chart_path)
