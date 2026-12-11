import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()

# Setup style
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

# Title
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p_title.add_run("RESEARCH GAP ANALYSIS")
run.font.size = Pt(16)
run.bold = True
p_title.paragraph_format.space_after = Pt(24)

# Section 1
p1 = doc.add_paragraph()
run1 = p1.add_run("The Research Gap (Limitations of Existing Work)")
run1.font.size = Pt(14)
run1.bold = True
p1.paragraph_format.space_after = Pt(12)

gaps = [
    "High Dependency on Intrusive Wearables: Existing stress detection systems that achieve high accuracy rely heavily on physically intrusive wearable devices (like chest straps or ECG monitors). These are uncomfortable for continuous 24/7 use, expensive, and lead to poor long-term user adherence.",
    "Low Accuracy with Smartphone-Only Data: While using smartphones for stress detection is far more practical and non-intrusive, existing studies struggle with performance, typically achieving much lower accuracy (around ~77.19%) when relying exclusively on smartphone data.",
    "\"Black Box\" Models & Lack of Explainability: Studies that do use complex machine learning or deep learning models fail to explain their predictions. The absence of Explainable Artificial Intelligence (XAI) means doctors and end-users have no idea why a high stress level was predicted, which severely hinders clinical trust.",
    "Sub-optimal Data Processing & Single-Algorithm Focus: Many existing works use basic, single-algorithm classifiers (like KNN or basic SVM) and lack systematic feature selection or proper handling of the inherent class imbalance present in real-world psychological datasets."
]

for gap in gaps:
    p = doc.add_paragraph(style='List Bullet')
    parts = gap.split(":", 1)
    if len(parts) == 2:
        r1 = p.add_run(parts[0] + ":")
        r1.bold = True
        p.add_run(parts[1])
    else:
        p.add_run(gap)

# Section 2
p2 = doc.add_paragraph()
p2.paragraph_format.space_before = Pt(24)
p2.paragraph_format.space_after = Pt(12)
run2 = p2.add_run("How Our Proposed Work Fills This Gap")
run2.font.size = Pt(14)
run2.bold = True

solutions = [
    "Smartphone-Only Approach: We eliminate the need for uncomfortable wearables by building a robust framework that relies exclusively on passive smartphone behavioral data (e.g., app usage, screen activity, Wi-Fi/Bluetooth stability).",
    "State-of-the-Art Stacking Ensemble: By replacing basic algorithms with an advanced Stacking Ensemble (combining Extra Trees, XGBoost, LightGBM, CatBoost, SVM, and an MLP Meta-Learner), we successfully push smartphone-only prediction accuracy to ~89.24%.",
    "Explainable AI (XAI) Integration: We bridge the transparency gap by integrating SHAP and LIME. Our system doesn't just predict stress; it mathematically explains exactly which digital behaviors (e.g., high app usage, low Wi-Fi stability) triggered the prediction.",
    "Rigorous Data Pipeline: We successfully handle class imbalance using SMOTE, remove outliers via RobustScaler, and apply strict ANOVA F-tests for optimal feature selection."
]

for sol in solutions:
    p = doc.add_paragraph(style='List Bullet')
    parts = sol.split(":", 1)
    if len(parts) == 2:
        r1 = p.add_run(parts[0] + ":")
        r1.bold = True
        p.add_run(parts[1])
    else:
        p.add_run(sol)

doc.save('Research_Gap_Analysis.docx')
print("Saved Research_Gap_Analysis.docx")
