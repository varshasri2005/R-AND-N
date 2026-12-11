import docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import shutil
import os

shutil.copy('Final_IEEE_Paper_V8.docx', 'Final_IEEE_Paper_V17.docx')

doc = docx.Document('Final_IEEE_Paper_V17.docx')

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

# 1. Update Abstract
new_abstract = "This project focuses on developing an automated framework for predicting human stress levels using only smartphone data. The proposed system analyzes important digital behavioral parameters recorded in repeated 3-hour chunks, such as app usage patterns, total time spent on applications, and the steadiness of network and Wi-Fi signals. The system uses data preprocessing, feature selection, class balancing, advanced ensemble machine learning, and explainable AI techniques to classify stress levels accurately.\n\nThe existing stress assessment process is addressed because traditional methods mainly depend on physical wearable devices, which are expensive, uncomfortable, and difficult to wear continuously in everyday life. To overcome the drawbacks of wearables, a robust data pipeline is built. The proposed approach handles feature selection, data scaling, and class imbalance using Variance Thresholding, ANOVA F-tests, RobustScaler, and the Synthetic Minority Over-sampling Technique (SMOTE) to ensure high-quality data representation.\n\nThe proposed system is developed and evaluated using Python, with libraries and frameworks such as Scikit-learn, Imbalanced-learn, XGBoost, LightGBM, CatBoost, SHAP, and LIME. Different machine learning models are evaluated to design a highly reliable stacking ensemble, which blends the strengths of Extra Trees, LightGBM, XGBoost, CatBoost, and Support Vector Machine (SVM) models, utilizing a Multi-Layer Perceptron neural network as the final meta-learner. Finally, Explainable AI tools are integrated to interpret the model's decisions, making the system transparent, trustworthy, and a highly scalable alternative to traditional wearable stress monitors."

abstract_replaced = False
for p in doc.paragraphs:
    if ('Abstract' in p.text or 'ABSTRACT' in p.text) and not abstract_replaced:
        for j, r in enumerate(p.runs):
            if 'Abstract' in r.text or 'ABSTRACT' in r.text:
                # Keep this run
                pass
            elif j > 0 and ('Abstract' in p.runs[j-1].text or 'ABSTRACT' in p.runs[j-1].text):
                r.text = ' ' + new_abstract
            else:
                r.text = ''
        abstract_replaced = True
    elif abstract_replaced:
        if 'Keywords' in p.text or 'Index Terms' in p.text or 'INTRODUCTION' in p.text or 'I.' in p.text:
            break
        if len(p.text.strip()) > 0:
            for r in p.runs:
                r.text = ''

# 2. Add Research Gap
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

if target_p:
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

# 3. Replace Images Safely and perfectly fit them in 1 column (3.4 inches)
image_map = {
    "Overall System Architecture": ("PaperStyle_Overall_Architecture.png", 3.4),
    "Accuracy Comparison Bar Chart": ("new_chart_1_accuracy.png", 3.4),
    "F1-Score Progress Line Chart": ("new_chart_2_f1.png", 3.4),
    "Confusion Matrix": ("new_cm_high_res.png", 3.4),
    "SHAP Feature Importance Plot": ("shap_summary_plot.png", 3.4)
}

remove_architectures = [
    "Extra Trees Architecture",
    "XGBoost Architecture",
    "LightGBM Architecture",
    "Stacking Ensemble Architecture"
]

paragraphs_to_remove = []

for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if text.startswith("Fig."):
        for key, (img_path, width_val) in image_map.items():
            if key in text:
                prev_p = doc.paragraphs[i-1]
                if prev_p._element.getparent() is not None:
                    prev_p._element.getparent().remove(prev_p._element)
                
                new_p = p.insert_paragraph_before()
                new_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = new_p.add_run()
                if os.path.exists(img_path):
                    run.add_picture(img_path, width=Inches(width_val))
                else:
                    print(f"Warning: {img_path} not found.")
        
        for key in remove_architectures:
            if key in text:
                prev_p = doc.paragraphs[i-1]
                if prev_p._element.getparent() is not None:
                    paragraphs_to_remove.append(prev_p)
                paragraphs_to_remove.append(p)

for p in paragraphs_to_remove:
    if p._element.getparent() is not None:
        p._element.getparent().remove(p._element)

doc.save('Final_IEEE_Paper_V17.docx')
print("Paper V17 built with perfect column-width images.")
