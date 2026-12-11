import json

notebook_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        
        # Check if this cell contains chart code
        is_chart_cell = False
        for i, line in enumerate(source):
            if "df_compare = pd.DataFrame" in line:
                is_chart_cell = True
                
        if is_chart_cell:
            # We insert a deduplication line after the dataframe creation
            new_source = []
            for line in source:
                new_source.append(line)
                if "df_compare = pd.DataFrame" in line:
                    new_source.append("df_compare = df_compare.drop_duplicates(subset=['Model']).reset_index(drop=True)\n")
                    new_source.append("plt.rcParams['figure.figsize'] = (14, 8)\n") # make graphs wider
            cell['source'] = new_source

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)

print("Notebook charts fixed (dropped duplicates and increased figure size).")
