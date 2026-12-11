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
            new_source = []
            for line in source:
                if line == "# --- Generating Bar Charts ---\n" or line == "# --- Generating Advanced Charts ---\n" or line == "# --- Generating Final Charts ---\n":
                    break
                new_source.append(line)
            
            # Now append final charting code
            chart_code = [
                "# --- Generating Final Charts ---\n",
                "import numpy as np\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n",
                "\n",
                "df_compare = pd.DataFrame({'Model': model_names, 'Accuracy': accuracies, 'F1-Score': f1_scores, 'Precision': precisions, 'Recall': recalls}).sort_values(by='Accuracy', ascending=False)\n",
                "\n",
                "# 1. Bar Chart (Accuracy)\n",
                "plt.figure(figsize=(10, 6))\n",
                "plt.bar(df_compare['Model'], df_compare['Accuracy'], color='#3498db', width=0.5)\n",
                "plt.xlabel('Machine Learning Model')\n",
                "plt.ylabel('Accuracy Score')\n",
                "plt.title('Accuracy Comparison (Bar Chart)')\n",
                "plt.xticks(rotation=15)\n",
                "plt.ylim(0, 1.05)\n",
                "plt.grid(axis='y', linestyle='--', alpha=0.7)\n",
                "for i, v in enumerate(df_compare['Accuracy']):\n",
                "    plt.text(i, v + 0.01, f\"{v:.4f}\", ha='center', fontweight='bold')\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 2. Line Chart (F1-Score)\n",
                "plt.figure(figsize=(10, 6))\n",
                "plt.plot(df_compare['Model'], df_compare['F1-Score'], marker='o', markersize=10, color='#e74c3c', linewidth=3)\n",
                "plt.xlabel('Machine Learning Model')\n",
                "plt.ylabel('F1-Score')\n",
                "plt.title('F1-Score Trend (Line Chart)')\n",
                "plt.xticks(rotation=15)\n",
                "plt.grid(True, linestyle='--', alpha=0.6)\n",
                "for i, v in enumerate(df_compare['F1-Score']):\n",
                "    plt.text(i, v + 0.015, f\"{v:.4f}\", ha='center', fontweight='bold')\n",
                "plt.tight_layout()\n",
                "plt.show()\n",
                "\n",
                "# 3. Pie Chart (Relative Accuracy Representation)\n",
                "plt.figure(figsize=(8, 8))\n",
                "explode = [0.1 if i == 0 else 0 for i in range(len(df_compare))] # Explode the highest accuracy model\n",
                "plt.pie(df_compare['Accuracy'], labels=df_compare['Model'], autopct='%1.1f%%', startangle=140, explode=explode, shadow=True, colors=plt.cm.Paired.colors)\n",
                "plt.title('Relative Model Performance (Pie Chart)', fontweight='bold')\n",
                "plt.tight_layout()\n",
                "plt.show()\n"
            ]
            cell['source'] = new_source + chart_code
            print("Successfully updated the models and added the requested charts to the notebook.")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)
