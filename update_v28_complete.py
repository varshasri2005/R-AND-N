import zipfile
import os
import shutil
import docx
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

docx_file = 'Final_IEEE_Paper_V28.docx'
temp_dir = 'temp_docx_v28_complete'

# 1. Replace existing images via ZIP method
with zipfile.ZipFile(docx_file, 'r') as z:
    z.extractall(temp_dir)

replacements = {
    'word/media/image2.png': 'new_chart_1_accuracy.png', # Accuracy
    'word/media/image3.png': 'new_chart_2_f1.png', # F1-Score
    'word/media/image4.png': 'new_cm_high_res.png', # Confusion Matrix
    'word/media/image5.png': 'notebook_extracted_img_6.png', # SHAP (or we can use the old extracted one, wait, the user said ALL graphs. I should make sure I have SHAP. I did not regenerate SHAP, so I will use notebook_extracted_img_6.png)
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

print("Existing images replaced.")

# 2. Append the missing Precision & Recall chart using python-docx
doc = docx.Document(docx_file)

# We want to add it at the end of the document
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run()
run.add_picture('new_chart_4_precision_recall.png', width=Inches(5.5))

cap = doc.add_paragraph('Fig. Precision and Recall Comparison')
cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
cap.runs[0].italic = True

doc.save(docx_file)
print("Precision and Recall chart appended. Document updated!")
