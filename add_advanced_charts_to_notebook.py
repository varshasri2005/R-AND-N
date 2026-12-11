import json
import os

notebook_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        if len(source) > 0 and '--- Step 8: Training Proposed ML Models ---' in source[0]:
            # We need to find where the charting code starts and replace it.
            # If '# --- Generating Bar Charts ---\n' is present, we remove it and everything after.
            new_source = []
            for line in source:
                if line == "# --- Generating Bar Charts ---\n" or line == "# --- Generating Advanced Charts ---\n":
                    break
                new_source.append(line)
            
            # Now append advanced charting code
            chart_code = [
                "# --- Generating Advanced Charts ---\n",
                "import numpy as np\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n",
                "import seaborn as sns\n",
                "from math import pi\n",
                "\n",
                "df_compare = pd.DataFrame({'Model': model_names, 'Accuracy': accuracies, 'F1-Score': f1_scores, 'Precision': precisions, 'Recall': recalls}).sort_values(by='Accuracy')\n",
                "\n",
                "# 1. Line Plot showing Accuracy Increment (Progression)\n",
                "plt.figure(figsize=(10, 6))\n",
                "plt.plot(df_compare['Model'], df_compare['Accuracy'], marker='o', markersize=10, color='#e74c3c', linewidth=3, linestyle='-')\n",
                "plt.fill_between(df_compare['Model'], df_compare['Accuracy'], alpha=0.2, color='#e74c3c')\n",
                "plt.xlabel('Machine Learning Model', fontsize=12)\n",
                "plt.ylabel('Accuracy Score', fontsize=12)\n",
                "plt.title('Accuracy Increment Across Models', fontsize=16, fontweight='bold')\n",
                "plt.xticks(rotation=15)\n",
                "plt.ylim(min(df_compare['Accuracy']) - 0.05, 1.05)\n",
                "plt.grid(True, linestyle='--', alpha=0.6)\n",
                "for i, v in enumerate(df_compare['Accuracy']):\n",
                "    plt.text(i, v + 0.015, f\"{v:.4f}\", ha='center', fontweight='bold', color='black')\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 2. Radar Chart (Spider Chart) for all metrics\n",
                "categories = ['Accuracy', 'F1-Score', 'Precision', 'Recall']\n",
                "N = len(categories)\n",
                "angles = [n / float(N) * 2 * pi for n in range(N)]\n",
                "angles += angles[:1]\n",
                "\n",
                "fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(polar=True))\n",
                "ax.set_theta_offset(pi / 2)\n",
                "ax.set_theta_direction(-1)\n",
                "plt.xticks(angles[:-1], categories, size=12)\n",
                "ax.set_rlabel_position(0)\n",
                "plt.yticks([0.2, 0.4, 0.6, 0.8, 1.0], [\"0.2\", \"0.4\", \"0.6\", \"0.8\", \"1.0\"], color=\"grey\", size=8)\n",
                "plt.ylim(0, 1.05)\n",
                "\n",
                "colors = sns.color_palette('husl', len(df_compare))\n",
                "for i, row in enumerate(df_compare.iterrows()):\n",
                "    values = row[1][categories].values.flatten().tolist()\n",
                "    values += values[:1]\n",
                "    ax.plot(angles, values, linewidth=2, linestyle='solid', label=row[1]['Model'], color=colors[i])\n",
                "    ax.fill(angles, values, alpha=0.1, color=colors[i])\n",
                "\n",
                "plt.title('Model Performance Radar Chart', size=16, fontweight='bold', y=1.1)\n",
                "plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))\n",
                "plt.tight_layout()\n",
                "plt.show()\n"
            ]
            cell['source'] = new_source + chart_code
            print("Successfully updated the models and added advanced charting code to the notebook.")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)
