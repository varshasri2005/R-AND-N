import zipfile
import os
import shutil

docx_file = 'Final_IEEE_Paper_V28.docx'
temp_dir = 'temp_docx_v28_replace'

# Unzip
with zipfile.ZipFile(docx_file, 'r') as z:
    z.extractall(temp_dir)

# Replace images
replacements = {
    'word/media/image2.png': 'notebook_extracted_img_1.png', # Accuracy
    'word/media/image3.png': 'notebook_extracted_img_2.png', # F1-Score
    'word/media/image4.png': 'notebook_extracted_img_5.png', # Confusion Matrix
    'word/media/image5.png': 'notebook_extracted_img_6.png', # SHAP
}

for target, source in replacements.items():
    target_path = os.path.join(temp_dir, target)
    if os.path.exists(source) and os.path.exists(target_path):
        shutil.copy(source, target_path)
        print(f"Replaced {target} with {source}")

# Zip back
with zipfile.ZipFile(docx_file, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(temp_dir):
        for file in files:
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, temp_dir)
            z.write(file_path, arcname)

print("Docx notebook images replaced successfully in V28.")
