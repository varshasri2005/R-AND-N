import json

with open('Proposed_Stress_Prediction_Notebook.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)
    
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        new_source = []
        for line in cell['source']:
            if 'plt.text(i, v + 0.02' in line:
                line = line.replace('v + 0.02', 'v + 0.005')
            if 'plt.text(i, v + 0.015' in line:
                line = line.replace('v + 0.015', 'v + 0.005')
            if 'ax.bar_label(' in line and 'fmt=\'%.4f\'' in line:
                if 'rotation=90' not in line:
                    line = line.replace('fontsize=10)', 'fontsize=10, rotation=90)')
            new_source.append(line)
        cell['source'] = new_source

with open('Proposed_Stress_Prediction_Notebook.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)
