import json
import os

notebook_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        if len(source) > 0 and '--- Step 8: Training Proposed ML Models ---' in source[0]:
            # Update the source to store metrics
            new_source = []
            for line in source:
                if line == "for name, clf in classifiers.items():\n":
                    new_source.append("model_names = []\n")
                    new_source.append("accuracies = []\n")
                    new_source.append("f1_scores = []\n")
                    new_source.append("precisions = []\n")
                    new_source.append("recalls = []\n")
                    new_source.append(line)
                elif line == "    print(f\"{name} -> Accuracy: {acc*100:.2f}%, F1-Score: {f1*100:.2f}%\")\n":
                    new_source.append("    prec = precision_score(y_test, y_pred, average='weighted', zero_division=0)\n")
                    new_source.append("    rec = recall_score(y_test, y_pred, average='weighted', zero_division=0)\n")
                    new_source.append("    model_names.append(name)\n")
                    new_source.append("    accuracies.append(acc)\n")
                    new_source.append("    f1_scores.append(f1)\n")
                    new_source.append("    precisions.append(prec)\n")
                    new_source.append("    recalls.append(rec)\n")
                    new_source.append(line)
                else:
                    new_source.append(line)
            
            # Append charting code at the end of the cell
            chart_code = [
                "\n",
                "# --- Generating Bar Charts ---\n",
                "import numpy as np\n",
                "import pandas as pd\n",
                "df_compare = pd.DataFrame({'Model': model_names, 'Accuracy': accuracies, 'F1-Score': f1_scores, 'Precision': precisions, 'Recall': recalls}).sort_values(by='Accuracy', ascending=False)\n",
                "x_indices = np.arange(len(df_compare))\n",
                "bar_width = 0.5\n",
                "\n",
                "# 1. Accuracy Comparison\n",
                "plt.figure(figsize=(10, 6))\n",
                "plt.bar(x_indices, df_compare['Accuracy'], bar_width, color='#3498db')\n",
                "plt.xlabel('Machine Learning Model')\n",
                "plt.ylabel('Accuracy Score')\n",
                "plt.title('Proposed Models - Accuracy Comparison')\n",
                "plt.xticks(x_indices, df_compare['Model'], rotation=15)\n",
                "plt.ylim(0, 1.05)\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 2. F1-Score Comparison\n",
                "plt.figure(figsize=(10, 6))\n",
                "plt.bar(x_indices, df_compare['F1-Score'], bar_width, color='#2ecc71')\n",
                "plt.xlabel('Machine Learning Model')\n",
                "plt.ylabel('F1-Score')\n",
                "plt.title('Proposed Models - F1-Score Comparison')\n",
                "plt.xticks(x_indices, df_compare['Model'], rotation=15)\n",
                "plt.ylim(0, 1.05)\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 3. Precision vs Recall Grouped Bar Chart\n",
                "plt.figure(figsize=(12, 7))\n",
                "width = 0.35\n",
                "plt.bar(x_indices - width/2, df_compare['Precision'], width, label='Precision', color='#9b59b6')\n",
                "plt.bar(x_indices + width/2, df_compare['Recall'], width, label='Recall', color='#f1c40f')\n",
                "plt.xlabel('Machine Learning Model')\n",
                "plt.ylabel('Score')\n",
                "plt.title('Proposed Models - Precision vs Recall')\n",
                "plt.xticks(x_indices, df_compare['Model'], rotation=15)\n",
                "plt.ylim(0, 1.05)\n",
                "plt.legend(loc='lower right')\n",
                "plt.tight_layout()\n",
                "plt.show()\n"
            ]
            cell['source'] = new_source + chart_code
            print("Successfully updated the models and added charting code to the notebook.")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)
