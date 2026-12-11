import json

notebook_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

for cell in notebook.get('cells', []):
    if cell.get('cell_type') == 'code':
        source = cell.get('source', [])
        for i, line in enumerate(source):
            if 'shap.summary_plot(shap_interaction_values' in line:
                # Need to add subplots_adjust after this or tight_layout
                # Let's see if we can find tight_layout
                pass
        
        # Simpler approach, replace specific lines
        new_source = []
        for line in source:
            new_source.append(line)
            if 'shap.summary_plot(shap_interaction_values' in line:
                new_source.append("        plt.subplots_adjust(bottom=0.25)\n")
        cell['source'] = new_source

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)
print("Notebook updated!")
