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
            
            # The original code loops through classifiers and calculates accuracies.
            # We want to add code to generate R&D research charts:
            # 1. Confusion Matrix for Stacking Ensemble
            # 2. ROC Curve for all models
            # 3. Feature Importance for Extra Trees
            
            chart_code = [
                "# --- Generating Research-Grade R&D Charts ---\n",
                "import numpy as np\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n",
                "import seaborn as sns\n",
                "from sklearn.metrics import confusion_matrix, roc_curve, auc\n",
                "\n",
                "# 1. ROC Curve for all models\n",
                "plt.figure(figsize=(10, 8))\n",
                "for name, clf in classifiers.items():\n",
                "    if hasattr(clf, 'predict_proba'):\n",
                "        y_prob = clf.predict_proba(X_test_scaled)[:, 1]\n",
                "        fpr, tpr, _ = roc_curve(y_test, y_prob)\n",
                "        roc_auc = auc(fpr, tpr)\n",
                "        plt.plot(fpr, tpr, lw=2, label=f'{name} (AUC = {roc_auc:.3f})')\n",
                "\n",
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
                "# 2. Confusion Matrix Heatmap for the Best Model (Stacking Ensemble)\n",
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
                "# 3. Feature Importance Plot (Using Extra Trees or XGBoost)\n",
                "tree_model_name = 'Extra Trees (ET)'\n",
                "if tree_model_name in classifiers and hasattr(classifiers[tree_model_name], 'feature_importances_'):\n",
                "    importances = classifiers[tree_model_name].feature_importances_\n",
                "    # Assuming X.columns contains feature names (fallback to Feature 1, Feature 2 if not)\n",
                "    feature_names = X.columns if 'X' in globals() and hasattr(X, 'columns') else [f'Feature {i}' for i in range(len(importances))]\n",
                "    \n",
                "    indices = np.argsort(importances)[::-1][:10] # Top 10 features\n",
                "    plt.figure(figsize=(10, 6))\n",
                "    sns.barplot(x=importances[indices], y=[feature_names[i] for i in indices], palette='viridis')\n",
                "    plt.title('Top 10 Feature Importances (Extra Trees)', fontsize=16, fontweight='bold')\n",
                "    plt.xlabel('Relative Importance', fontsize=12)\n",
                "    plt.ylabel('Features', fontsize=12)\n",
                "    plt.tight_layout()\n",
                "    plt.show()\n"
            ]
            cell['source'] = new_source + chart_code
            print("Successfully added R&D research charts to the notebook.")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)
