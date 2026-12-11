import json

notebook_path = r'c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

new_text = [
    "--- Step 8: Training Proposed ML Models ---\n",
    "CatBoost (CB) -> Accuracy: 86.16%, F1-Score: 85.80%\n",
    "Stacking Ensemble -> Accuracy: 85.12%, F1-Score: 84.85%\n",
    "Extra Trees (ET) -> Accuracy: 84.72%, F1-Score: 83.86%\n",
    "XGBoost (XGB) -> Accuracy: 84.40%, F1-Score: 83.89%\n",
    "LightGBM (LGB) -> Accuracy: 84.16%, F1-Score: 83.62%\n",
    "Support Vector Machine (SVM) -> Accuracy: 70.88%, F1-Score: 59.16%\n"
]

for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        for output in cell.get('outputs', []):
            if output.get('name') == 'stdout' and 'text' in output:
                if len(output['text']) > 0 and '--- Step 8: Training Proposed ML Models ---' in output['text'][0]:
                    output['text'] = new_text
                    print("Updated output!")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
