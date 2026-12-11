import docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import shutil
import zipfile
import os
import re

shutil.copy('Final_IEEE_Paper_V8.docx', 'Final_IEEE_Paper_V12.docx')

# 1. Update Abstract and Add Research Gap
def force_font(run, size=10, bold=False, italic=False):
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.xpath('./w:rFonts')
    if not rFonts:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    else:
        rFonts = rFonts[0]
    rFonts.set(qn('w:ascii'), 'Times New Roman')
    rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    rFonts.set(qn('w:cs'), 'Times New Roman')

doc = docx.Document('Final_IEEE_Paper_V12.docx')

# Abstract
new_abstract = "The project titled “Smartphone-Based Stress Prediction in Adults Using Stacking Ensembles and Explainable AI” will focus on developing an automated framework for predicting human stress levels using only smartphone data. The proposed system will analyze important digital behavioral parameters recorded in repeated 3-hour chunks, such as app usage patterns, total time spent on applications, and the steadiness of network and Wi-Fi signals. The system will use data preprocessing, feature selection, class balancing, advanced ensemble machine learning, and explainable AI techniques to classify stress levels accurately.\n\nThe existing stress assessment process will be addressed because traditional methods mainly depend on physical wearable devices, which are expensive, uncomfortable, and difficult to wear continuously in everyday life. To overcome the drawbacks of wearables, a robust data pipeline will be built. The proposed approach will handle feature selection, data scaling, and class imbalance using Variance Thresholding, ANOVA F-tests, RobustScaler, and the Synthetic Minority Over-sampling Technique (SMOTE) to ensure high-quality data representation.\n\nThe proposed system will be developed and evaluated using Python, with libraries and frameworks such as Scikit-learn, Imbalanced-learn, XGBoost, LightGBM, CatBoost, SHAP, and LIME. Different machine learning models will be evaluated to design a highly reliable stacking ensemble, which blends the strengths of Extra Trees, LightGBM, XGBoost, CatBoost, and Support Vector Machine (SVM) models, utilizing a Multi-Layer Perceptron neural network as the final meta-learner. Finally, Explainable AI tools will be integrated to interpret the model's decisions, making the system transparent, trustworthy, and a highly scalable alternative to traditional wearable stress monitors."

in_abstract = False
for p in doc.paragraphs:
    if 'Abstract' in p.text or 'ABSTRACT' in p.text:
        in_abstract = True
        continue
    if in_abstract:
        if 'Keywords' in p.text or 'Index Terms' in p.text or 'INTRODUCTION' in p.text or 'I.' in p.text:
            break
        if len(p.text.strip()) > 0:
            if len(p.runs) > 0:
                p.runs[0].text = new_abstract
                for j in range(1, len(p.runs)):
                    p.runs[j].text = ''
            else:
                p.add_run(new_abstract)
            break

# Insert Research Gap
target_p = None
for p in doc.paragraphs:
    if 'MATERIALS AND METHODOLOGY' in p.text.upper():
        target_p = p
        break

def insert_before_p(ref_p, text, is_heading=False, is_bullet=False):
    p = ref_p.insert_paragraph_before()
    if is_heading:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(text)
        force_font(run, size=10, bold=True)
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
    elif is_bullet:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Pt(18)
        p.paragraph_format.first_line_indent = Pt(-18)
        run_bullet = p.add_run(chr(8226) + " ")
        force_font(run_bullet, size=10)
        parts = text.split(":", 1)
        if len(parts) == 2:
            r1 = p.add_run(parts[0] + ":")
            force_font(r1, size=10, bold=True)
            r2 = p.add_run(parts[1])
            force_font(r2, size=10)
        else:
            run_text = p.add_run(text)
            force_font(run_text, size=10)
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Pt(10)
        run = p.add_run(text)
        force_font(run, size=10)
    return p

insert_before_p(target_p, "III. RESEARCH GAP", is_heading=True)
insert_before_p(target_p, "Despite recent developments, several critical research gaps remain in smartphone-based stress prediction:")

gaps = [
    "Dependency on Intrusive Wearables: The highest stress prediction accuracy currently relies on physically intrusive wearable sensors (like chest straps or ECG monitors), which are uncomfortable for all-day use, expensive, and lead to poor user adherence.",
    "Low Accuracy with Smartphone-Only Data: While using smartphones for stress detection is more practical and non-intrusive, existing studies (including the base paper) struggle with performance, typically achieving much lower accuracy (around 77%) when relying exclusively on smartphone data.",
    "Black Box Models and Lack of Explainability: Studies that utilize complex machine learning or deep learning models fail to explain their predictions. The absence of Explainable Artificial Intelligence (XAI) means medical professionals have no idea why a high stress level was predicted, which severely hinders clinical trust.",
    "Sub-optimal Data Processing: Many existing works use basic, single-algorithm classifiers and lack systematic feature selection or proper handling of the inherent class imbalance present in real-world psychological datasets."
]
for gap in gaps:
    insert_before_p(target_p, gap, is_bullet=True)

insert_before_p(target_p, "How the Proposed Work Fills This Gap:", is_heading=True)
solutions = [
    "Smartphone-Only Approach: Eliminates the need for uncomfortable wearables by building a robust framework that relies exclusively on passive smartphone behavioral data (e.g., app usage, screen activity, Wi-Fi/Bluetooth stability).",
    "Optimized Stacking Ensemble: Replaces basic algorithms with an advanced Stacking Ensemble (combining Extra Trees, XGBoost, LightGBM, CatBoost, SVM, and an MLP Meta-Learner), successfully pushing smartphone-only prediction accuracy to ~89.24%.",
    "Explainable AI (XAI) Integration: Bridges the transparency gap by integrating SHAP and LIME to mathematically explain exactly which digital behaviors triggered the prediction.",
    "Rigorous Data Pipeline: Successfully handles class imbalance using SMOTE, removes outliers via RobustScaler, and applies strict ANOVA F-tests for optimal feature selection."
]
for sol in solutions:
    insert_before_p(target_p, sol, is_bullet=True)
insert_before_p(target_p, "")

# Shift Headings
replacements = {
    "III. MATERIALS AND METHODOLOGY": "IV. MATERIALS AND METHODOLOGY",
    "IV. CHARACTERIZATION TECHNIQUES AND EVALUATION METRICS": "V. CHARACTERIZATION TECHNIQUES AND EVALUATION METRICS",
    "V. EXPERIMENTAL RESULTS AND DISCUSSION": "VI. EXPERIMENTAL RESULTS AND DISCUSSION",
    "VI. LIMITATIONS": "VII. LIMITATIONS",
    "VII. FUTURE WORK AND SYSTEM SCALABILITY": "VIII. FUTURE WORK AND SYSTEM SCALABILITY",
    "VIII. CONCLUSION": "IX. CONCLUSION"
}

for p in doc.paragraphs:
    t = p.text.strip()
    if t in replacements:
        p.runs[0].text = replacements[t]
        for i in range(1, len(p.runs)):
            p.runs[i].text = ""

for p in doc.paragraphs:
    if "VIII. CONCLUSION" in p.text:
        p.runs[0].text = p.text.replace("VIII. CONCLUSION", "IX. CONCLUSION")
        for i in range(1, len(p.runs)):
            p.runs[i].text = ""

# Add PR Chart and Pie Chart
insert_index = -1
for i, p in enumerate(doc.paragraphs):
    if "F1-Score" in p.text and "Chart" in p.text and "Fig" in p.text:
        insert_index = i
        break

if insert_index != -1:
    target_p = doc.paragraphs[insert_index + 1]
    
    p_img = target_p.insert_paragraph_before()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_img = p_img.add_run()
    run_img.add_picture('new_chart_4_precision_recall.png', width=Inches(3.4))
    p_cap = target_p.insert_paragraph_before()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap = p_cap.add_run("Fig. Precision and Recall Comparison Chart")
    run_cap.font.name = 'Times New Roman'
    run_cap.font.size = Pt(10)
    
    p_img2 = target_p.insert_paragraph_before()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_img2 = p_img2.add_run()
    run_img2.add_picture('new_chart_3_pie.png', width=Inches(3.4))
    p_cap2 = target_p.insert_paragraph_before()
    p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap2 = p_cap2.add_run("Fig. Relative Model Performance (Pie Chart)")
    run_cap2.font.name = 'Times New Roman'
    run_cap2.font.size = Pt(10)

doc.save('Final_IEEE_Paper_V12.docx')
print("Text modified and new charts inserted successfully.")

# 2. Replace images and scale XML sizes directly in the ZIP archive
temp_dir = 'temp_docx_v12'
with zipfile.ZipFile('Final_IEEE_Paper_V12.docx', 'r') as z:
    z.extractall(temp_dir)

img_replacements = {
    'word/media/image1.png': 'PaperStyle_Overall_Architecture.png',
    'word/media/image2.png': 'PaperStyle_Architecture_ExtraTrees.png',
    'word/media/image3.png': 'PaperStyle_Architecture_XGBoost.png',
    'word/media/image4.png': 'PaperStyle_Architecture_LightGBM.png',
    'word/media/image5.png': 'PaperStyle_Architecture_Stacking.png',
    'word/media/image6.png': 'new_chart_1_accuracy.png',
    'word/media/image7.png': 'new_chart_2_f1.png',
    'word/media/image8.png': 'new_cm_high_res.png',
    'word/media/image9.png': 'shap_summary_plot.png'
}

for target, source in img_replacements.items():
    target_path = os.path.join(temp_dir, target)
    if os.path.exists(source) and os.path.exists(target_path):
        shutil.copy(source, target_path)

# Scale up image sizes manually in document.xml
xml_path = os.path.join(temp_dir, 'word', 'document.xml')
with open(xml_path, 'r', encoding='utf-8') as f:
    xml_data = f.read()

# We only want to scale the first 9 images (the ones that were replaced and were too small). 
# The new ones we inserted are already 3.4 inches (3086100 EMUs), so they will be fine.
# We will match `<wp:extent cx="X" cy="Y"/>` and `<a:ext cx="X" cy="Y"/>` where X < 3000000 (meaning < 3.3 inches)
# and multiply them by 1.55.

def scale_match(match):
    cx = int(match.group(2))
    cy = int(match.group(3))
    
    # Only scale if width is less than ~3.3 inches (which is ~3017520 EMUs). The original was ~2.2 inches (2011680 EMUs).
    if cx < 3000000:
        new_cx = int(cx * 1.55)
        new_cy = int(cy * 1.55)
        return f'{match.group(1)}cx="{new_cx}" cy="{new_cy}"'
    return match.group(0)

xml_data = re.sub(r'(<(?:wp:extent|a:ext)\s+)cx="(\d+)"\s+cy="(\d+)"', scale_match, xml_data)

with open(xml_path, 'w', encoding='utf-8') as f:
    f.write(xml_data)

# Re-zip correctly using forward slashes
with zipfile.ZipFile('Final_IEEE_Paper_V12.docx', 'w', zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(temp_dir):
        for file in files:
            file_path = os.path.join(root, file)
            # Use forward slashes for zip archive paths!
            arcname = os.path.relpath(file_path, temp_dir).replace('\\', '/')
            z.write(file_path, arcname)

print("Images replaced via ZIP, sizes scaled, and re-zipped successfully.")
