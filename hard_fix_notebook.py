import json

notebook_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source_str = "".join(cell['source'])
        if "df_compare = pd.DataFrame" in source_str or "Ultimate R&D Charts" in source_str or "Generating User Requested Charts" in source_str:
            cell['outputs'] = []
            
            new_source = [
                "# --- Generating Ultimate R&D Charts (FIXED) ---\n",
                "import numpy as np\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n",
                "import seaborn as sns\n",
                "from sklearn.metrics import confusion_matrix, roc_curve, auc\n",
                "import shap\n",
                "\n",
                "# CLEAN DATA (Remove duplicates caused by running cell multiple times)\n",
                "df_compare = pd.DataFrame({'Model': model_names, 'Accuracy': accuracies, 'F1-Score': f1_scores, 'Precision': precisions, 'Recall': recalls})\n",
                "df_compare = df_compare.drop_duplicates(subset=['Model']).reset_index(drop=True)\n",
                "df_compare = df_compare.sort_values(by='Accuracy', ascending=False)\n",
                "\n",
                "# 1. Bar Chart (Accuracy Comparison)\n",
                "plt.figure(figsize=(14, 8))\n",
                "sns.barplot(x='Model', y='Accuracy', data=df_compare, palette='viridis')\n",
                "plt.xlabel('Machine Learning Model', fontsize=14)\n",
                "plt.ylabel('Accuracy Score', fontsize=14)\n",
                "plt.title('Accuracy Comparison (Bar Chart)', fontsize=18, fontweight='bold')\n",
                "plt.xticks(rotation=20, ha='right', fontsize=12)\n",
                "plt.ylim(0, 1.1)\n",
                "plt.grid(axis='y', linestyle='--', alpha=0.7)\n",
                "for i, v in enumerate(df_compare['Accuracy']):\n",
                "    plt.text(i, v + 0.015, f\"{v:.4f}\", ha='center', fontweight='bold', fontsize=12)\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 2. F1-Score Progression (Line Chart)\n",
                "plt.figure(figsize=(14, 8))\n",
                "plt.plot(df_compare['Model'], df_compare['F1-Score'], marker='s', markersize=12, color='#e74c3c', linewidth=4, linestyle='-.')\n",
                "plt.fill_between(df_compare['Model'], df_compare['F1-Score'], alpha=0.1, color='#e74c3c')\n",
                "plt.xlabel('Machine Learning Model', fontsize=14)\n",
                "plt.ylabel('F1-Score', fontsize=14)\n",
                "plt.title('F1-Score Progression (Line Chart)', fontsize=18, fontweight='bold')\n",
                "plt.xticks(rotation=20, ha='right', fontsize=12)\n",
                "plt.ylim(min(df_compare['F1-Score']) - 0.1, 1.1)\n",
                "plt.grid(True, linestyle='--', alpha=0.6)\n",
                "for i, v in enumerate(df_compare['F1-Score']):\n",
                "    plt.text(i, v + 0.02, f\"{v:.4f}\", ha='center', fontweight='bold', fontsize=12)\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 3. Grouped Bar Chart (Accuracy & F1-Score)\n",
                "fig, ax = plt.subplots(figsize=(14, 8))\n",
                "x = np.arange(len(df_compare['Model']))\n",
                "width = 0.35\n",
                "ax.bar(x - width/2, df_compare['Accuracy'], width, label='Accuracy', color='#3498db')\n",
                "ax.bar(x + width/2, df_compare['F1-Score'], width, label='F1-Score', color='#2ecc71')\n",
                "ax.set_ylabel('Score', fontsize=14)\n",
                "ax.set_title('Stress Level Prediction Model Comparison (3-Hour Dataset)', fontsize=18, fontweight='bold')\n",
                "ax.set_xticks(x)\n",
                "ax.set_xticklabels(df_compare['Model'], rotation=20, ha='right', fontsize=12)\n",
                "ax.legend(loc='lower left', fontsize=12)\n",
                "plt.ylim(0, 1.2)\n",
                "plt.grid(axis='y', linestyle='--', alpha=0.7)\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 4. Confusion Matrix for Random Forest (or Best Model)\n",
                "model_to_plot = 'Random Forest' if 'Random Forest' in classifiers else list(classifiers.keys())[0]\n",
                "clf = classifiers[model_to_plot]\n",
                "y_pred_cm = clf.predict(X_test_scaled)\n",
                "cm = confusion_matrix(y_test, y_pred_cm)\n",
                "plt.figure(figsize=(10, 8))\n",
                "sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', annot_kws={'size': 14})\n",
                "plt.title(f'Confusion Matrix - {model_to_plot}', fontsize=18, fontweight='bold')\n",
                "plt.xlabel('Predicted', fontsize=14)\n",
                "plt.ylabel('Actual', fontsize=14)\n",
                "plt.tight_layout()\n",
                "plt.show()\n"
            ]
            cell['source'] = new_source

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)

print("Notebook charts hard-fixed!")
