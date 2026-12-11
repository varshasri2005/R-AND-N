import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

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

doc = docx.Document('Final_IEEE_Paper_V22.docx')

image_map = {
    "Fig. Overall System Architecture": ("PaperStyle_Overall_Architecture.png", 4.0),
    "Fig. Accuracy Comparison Bar Chart": ("new_chart_1_accuracy.png", 3.4),
    "Fig. F1-Score Progress Line Chart": ("new_chart_2_f1.png", 3.4),
    "Fig. Confusion Matrix": ("new_cm_high_res.png", 3.4),
    "Fig. SHAP Feature Importance Plot": ("shap_summary_plot.png", 3.4)
}

paragraphs_to_process = []
for i, p in enumerate(doc.paragraphs):
    if p.text.strip().startswith('Fig.'):
        paragraphs_to_process.append((i, p))

# Reverse so inserting paragraphs doesn't shift our targets
paragraphs_to_process.reverse()

for idx, p in paragraphs_to_process:
    text = p.text.strip()
    
    for key, (img_path, width_val) in image_map.items():
        if text.startswith(key):
            # Check paragraph before
            prev_p = doc.paragraphs[idx-1]
            # Try to remove the previous paragraph if it is empty (likely an image container)
            if len(prev_p.text.strip()) == 0 and prev_p._element.getparent() is not None:
                prev_p._element.getparent().remove(prev_p._element)
                
            # Create a new image paragraph
            img_p = p.insert_paragraph_before()
            img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = img_p.add_run()
            if os.path.exists(img_path):
                run.add_picture(img_path, width=Inches(width_val))
            else:
                print(f"Warning: {img_path} not found.")
                
            # If this is F1-Score, insert Precision and Recall just below it
            if key == "Fig. F1-Score Progress Line Chart":
                pr_p = p.insert_paragraph_before() # Inserts before the F1-Score caption? No, we want it AFTER F1 caption.
                # Actually, p is the caption. To insert AFTER the caption, we insert before the NEXT paragraph.
                # But it's easier to insert AFTER p:
                next_p = doc.paragraphs[idx+1]
                pr_img_p = next_p.insert_paragraph_before()
                pr_img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pr_run = pr_img_p.add_run()
                if os.path.exists("new_chart_4_precision_recall.png"):
                    pr_run.add_picture("new_chart_4_precision_recall.png", width=Inches(3.4))
                
                pr_cap_p = next_p.insert_paragraph_before()
                pr_cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap_run = pr_cap_p.add_run("Fig. Precision and Recall Comparison Chart")
                force_font(cap_run, size=8)

doc.save('Final_IEEE_Paper_V22.docx')
print("Successfully updated Final_IEEE_Paper_V22.docx in place.")
