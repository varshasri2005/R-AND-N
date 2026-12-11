import json

notebook_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        if len(cell['source']) > 0 and cell['source'][0].startswith('.  print("--- Step 9:'):
            cell['source'][0] = cell['source'][0].replace('.  print', 'print', 1)
            print("Fixed syntax error in Step 9 cell.")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)

print("Notebook saved successfully.")
