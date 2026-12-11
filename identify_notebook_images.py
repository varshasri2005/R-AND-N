import json

notebook_path = 'Proposed_Stress_Prediction_Notebook.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

image_count = 1
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        has_image = False
        for output in cell.get('outputs', []):
            if 'data' in output and 'image/png' in output['data']:
                has_image = True
                break
        if has_image:
            source = "".join(cell.get('source', []))
            print(f"Image {image_count}:")
            # Print the lines containing 'title'
            for line in source.split('\n'):
                if 'title' in line.lower():
                    print(line.strip())
            image_count += 1
