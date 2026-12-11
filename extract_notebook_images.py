import json
import base64
import os

notebook_path = 'Proposed_Stress_Prediction_Notebook.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

image_count = 1
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        for output in cell.get('outputs', []):
            if 'data' in output and 'image/png' in output['data']:
                img_data = output['data']['image/png']
                with open(f'notebook_extracted_img_{image_count}.png', 'wb') as img_file:
                    img_file.write(base64.b64decode(img_data))
                print(f"Saved notebook_extracted_img_{image_count}.png")
                image_count += 1
