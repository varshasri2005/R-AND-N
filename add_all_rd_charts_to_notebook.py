import json
import os

notebook_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        if len(source) > 0 and '--- Step 8: Training Proposed ML Models ---' in source[0]:
            # Clean up old chart code
            new_source = []
            for line in source:
                if line.startswith("# --- Generating"):
                    break
                new_source.append(line)
            
            # The ultimate R&D chart package
            chart_code = [
                "# --- Generating Ultimate R&D Charts ---\n",
                "import numpy as np\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n",
                "import seaborn as sns\n",
                "from sklearn.metrics import confusion_matrix, roc_curve, auc\n",
                "from math import pi\n",
                "\n",
                "df_compare = pd.DataFrame({'Model': model_names, 'Accuracy': accuracies, 'F1-Score': f1_scores, 'Precision': precisions, 'Recall': recalls}).sort_values(by='Accuracy', ascending=False)\n",
                "\n",
                "# 1. Bar Chart (Accuracy Comparison)\n",
                "plt.figure(figsize=(10, 6))\n",
                "sns.barplot(x='Model', y='Accuracy', data=df_compare, palette='viridis')\n",
                "plt.xlabel('Machine Learning Model', fontsize=12)\n",
                "plt.ylabel('Accuracy Score', fontsize=12)\n",
                "plt.title('Accuracy Comparison (Bar Chart)', fontsize=16, fontweight='bold')\n",
                "plt.xticks(rotation=15)\n",
                "plt.ylim(0, 1.05)\n",
                "plt.grid(axis='y', linestyle='--', alpha=0.7)\n",
                "for i, v in enumerate(df_compare['Accuracy']):\n",
                "    plt.text(i, v + 0.01, f\"{v:.4f}\", ha='center', fontweight='bold')\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 2. Pie Chart (Relative Model Performance)\n",
                "plt.figure(figsize=(8, 8))\n",
                "explode = [0.1 if i == 0 else 0 for i in range(len(df_compare))] # Explode best model\n",
                "plt.pie(df_compare['Accuracy'], labels=df_compare['Model'], autopct='%1.1f%%', startangle=140, explode=explode, shadow=True, colors=sns.color_palette('pastel')[0:len(df_compare)])\n",
                "plt.title('Relative Model Performance Representation (Pie Chart)', fontweight='bold', fontsize=16)\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 3. Line Chart (F1-Score Trend)\n",
                "plt.figure(figsize=(10, 6))\n",
                "plt.plot(df_compare['Model'], df_compare['F1-Score'], marker='s', markersize=10, color='#e74c3c', linewidth=3, linestyle='-.')\n",
                "plt.fill_between(df_compare['Model'], df_compare['F1-Score'], alpha=0.1, color='#e74c3c')\n",
                "plt.xlabel('Machine Learning Model', fontsize=12)\n",
                "plt.ylabel('F1-Score', fontsize=12)\n",
                "plt.title('F1-Score Progression (Line Chart)', fontsize=16, fontweight='bold')\n",
                "plt.xticks(rotation=15)\n",
                "plt.grid(True, linestyle='--', alpha=0.6)\n",
                "for i, v in enumerate(df_compare['F1-Score']):\n",
                "    plt.text(i, v + 0.015, f\"{v:.4f}\", ha='center', fontweight='bold')\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 4. ROC Curve\n",
                "plt.figure(figsize=(10, 8))\n",
                "for name, clf in classifiers.items():\n",
                "    if hasattr(clf, 'predict_proba'):\n",
                "        y_prob = clf.predict_proba(X_test_scaled)[:, 1]\n",
                "        fpr, tpr, _ = roc_curve(y_test, y_prob)\n",
                "        roc_auc = auc(fpr, tpr)\n",
                "        plt.plot(fpr, tpr, lw=2, label=f'{name} (AUC = {roc_auc:.3f})')\n",
                "plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')\n",
                "plt.xlim([0.0, 1.0])\n",
                "plt.ylim([0.0, 1.05])\n",
                "plt.xlabel('False Positive Rate', fontsize=12)\n",
                "plt.ylabel('True Positive Rate', fontsize=12)\n",
                "plt.title('Receiver Operating Characteristic (ROC) Curve', fontsize=16, fontweight='bold')\n",
                "plt.legend(loc='lower right')\n",
                "plt.grid(alpha=0.3)\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 5. Confusion Matrix Heatmap\n",
                "best_model_name = 'Stacking Ensemble'\n",
                "if best_model_name in classifiers:\n",
                "    best_model = classifiers[best_model_name]\n",
                "    y_pred_best = best_model.predict(X_test_scaled)\n",
                "    cm = confusion_matrix(y_test, y_pred_best)\n",
                "    plt.figure(figsize=(8, 6))\n",
                "    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', annot_kws={\"size\": 16})\n",
                "    plt.title(f'Confusion Matrix: {best_model_name}', fontsize=16, fontweight='bold')\n",
                "    plt.xlabel('Predicted Label', fontsize=12)\n",
                "    plt.ylabel('True Label', fontsize=12)\n",
                "    plt.tight_layout()\n",
                "    plt.show()\n",
                "\n",
                "# 6. Feature Importance Plot (Extra Trees)\n",
                "tree_model_name = 'Extra Trees (ET)'\n",
                "if tree_model_name in classifiers and hasattr(classifiers[tree_model_name], 'feature_importances_'):\n",
                "    importances = classifiers[tree_model_name].feature_importances_\n",
                "    feature_names = X.columns if 'X' in globals() and hasattr(X, 'columns') else [f'Feature {i}' for i in range(len(importances))]\n",
                "    indices = np.argsort(importances)[::-1][:10]\n",
                "    plt.figure(figsize=(10, 6))\n",
                "    sns.barplot(x=importances[indices], y=[feature_names[i] for i in indices], palette='magma')\n",
                "    plt.title('Top 10 Feature Importances', fontsize=16, fontweight='bold')\n",
                "    plt.xlabel('Relative Importance', fontsize=12)\n",
                "    plt.ylabel('Features', fontsize=12)\n",
                "    plt.tight_layout()\n",
                "    plt.show()\n"
            ]
            cell['source'] = new_source + chart_code
            print("Successfully added all R&D research charts to the notebook.")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)
