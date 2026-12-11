import docx
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

doc_name = 'Final_IEEE_Paper_V22.docx'
out_name = 'Final_IEEE_Paper_V23.docx'

doc = docx.Document(doc_name)

doc.add_page_break()
p = doc.add_paragraph("Appendix: Additional Implementation Graphs")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.runs[0].bold = True

graphs_to_add = [
    ("Heatmap of Experimental Results", "heatmap_experimental_results.png"),
    ("Custom Confusion Matrix", "custom_chart_confusion_matrix.png"),
    ("SHAP Interaction Chart", "custom_chart_shap_interaction.png"),
    ("Dataset Description", "dataset_description_correct.png"),
    ("Final Horizontal Architecture", "final_horizontal_architecture.png"),
    ("Updated Accuracy Chart", "final_updated_accuracy_chart.png"),
    ("Updated Confusion Matrix", "final_updated_confusion_matrix.png"),
    ("Updated F1 Score Chart", "final_updated_f1_chart.png"),
    ("Model Comparison Chart", "proposed_model_comparison_chart.png"),
    ("Precision Recall Chart", "new_chart_4_precision_recall.png"),
    ("Pie Chart Distribution", "new_chart_3_pie.png"),
]

for title, filename in graphs_to_add:
    if os.path.exists(filename):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(filename, width=Inches(5.0))
        
        cap = doc.add_paragraph(title)
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.runs[0].italic = True

doc.save(out_name)
print(f"Saved {out_name} with appended graphs.")
