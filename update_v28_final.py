import zipfile
import os
import shutil

docx_file = 'Final_IEEE_Paper_V28.docx'
temp_dir = 'temp_docx_v28_final_replace'

with zipfile.ZipFile(docx_file, 'r') as z:
    z.extractall(temp_dir)

replacements = {
    'word/media/image2.png': 'new_chart_1_accuracy.png',
    'word/media/image3.png': 'new_chart_2_f1.png',
    'word/media/image17.png': 'new_chart_4_precision_recall.png',
    'word/media/image18.png': 'proposed_model_comparison_chart.png',
}

for target, source in replacements.items():
    target_path = os.path.join(temp_dir, target)
    if os.path.exists(source) and os.path.exists(target_path):
        shutil.copy(source, target_path)

with zipfile.ZipFile(docx_file, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(temp_dir):
        for file in files:
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, temp_dir)
            z.write(file_path, arcname)

print("Images replaced with final beautiful styled charts.")
