import json
import base64
import os

notebook_path = 'Proposed_Stress_Prediction_Notebook.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Images to insert with their headers
images_to_add = [
    ("### 1. Accuracy Comparison", "new_chart_1_accuracy.png"),
    ("### 2. F1-Score Trend", "new_chart_2_f1.png"),
    ("### 3. Precision & Recall Comparison", "new_chart_4_precision_recall.png"),
    ("### 4. Relative Model Performance (Pie Chart)", "new_chart_3_pie.png"),
    ("### 5. Best Model Confusion Matrix", "new_cm_high_res.png"),
    ("### 6. Explainable AI (SHAP) Summary", "shap_summary_plot.png")
]

# We will add a main header cell first
main_header_cell = {
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## Final Experimental Results & Visualizations\n",
        "The following charts showcase the performance metrics and explainability results for the models evaluated in this study."
    ]
}

cells_to_add = [main_header_cell]

for title, img_path in images_to_add:
    if not os.path.exists(img_path):
        print(f"Warning: {img_path} not found.")
        continue
        
    with open(img_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
        
    cell = {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            f"{title}\n",
            f"![{img_path}](data:image/png;base64,{encoded_string})"
        ]
    }
    cells_to_add.append(cell)

# Check if we already added a "Final Experimental Results & Visualizations" section to avoid duplicates
existing_titles = [cell.get('source', [''])[0] for cell in nb['cells'] if cell['cell_type'] == 'markdown' and len(cell.get('source', [])) > 0]

if "## Final Experimental Results & Visualizations\n" in existing_titles:
    print("Visualizations already exist in the notebook. Removing old ones and appending new ones.")
    # Remove everything from this header onwards
    start_idx = -1
    for i, cell in enumerate(nb['cells']):
        if cell['cell_type'] == 'markdown' and len(cell.get('source', [])) > 0 and cell['source'][0] == "## Final Experimental Results & Visualizations\n":
            start_idx = i
            break
    if start_idx != -1:
        nb['cells'] = nb['cells'][:start_idx]

# Append the new cells
nb['cells'].extend(cells_to_add)

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print("Successfully injected all final high-res charts into the notebook.")
