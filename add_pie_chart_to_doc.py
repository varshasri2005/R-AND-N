import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document('Final_IEEE_Paper_V10.docx')

insert_index = -1
# Find the Precision & Recall chart or the Accuracy chart to insert after
for i, p in enumerate(doc.paragraphs):
    if "Precision and Recall Comparison Chart" in p.text and "Fig" in p.text:
        insert_index = i
        break

if insert_index == -1:
    # Fallback to Accuracy chart
    for i, p in enumerate(doc.paragraphs):
        if "Accuracy" in p.text and "Comparison" in p.text and "Fig" in p.text:
            insert_index = i
            break

if insert_index != -1:
    target_p = doc.paragraphs[insert_index + 1] if insert_index + 1 < len(doc.paragraphs) else doc.paragraphs[-1]
    
    # Insert new paragraph for image
    p_img = target_p.insert_paragraph_before()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_img = p_img.add_run()
    run_img.add_picture('new_chart_3_pie.png', width=Inches(3.4))
    
    # Insert new paragraph for caption
    p_cap = target_p.insert_paragraph_before()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap = p_cap.add_run("Fig. Relative Model Performance (Pie Chart)")
    run_cap.font.name = 'Times New Roman'
    run_cap.font.size = Pt(10)
    
    doc.save('Final_IEEE_Paper_V10.docx')
    print("Pie chart inserted successfully.")
else:
    print("Could not find a place to insert the Pie Chart.")
