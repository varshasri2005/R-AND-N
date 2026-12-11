import docx
from docx.shared import Inches as DocxInches, Pt as DocxPt, RGBColor as DocxRGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc_path = "c:/Users/DELL/OneDrive/Desktop/R and D/Base_Paper_vs_Proposed_Work_Comparison_Flowchart.docx"
doc = docx.Document(doc_path)

# Add Page Break
doc.add_page_break()

# Heading for Statistical Evaluation & Charts
p_head = doc.add_paragraph()
r_head = p_head.add_run("Statistical & Graphical Performance Comparison (Bar & Pie Charts)")
r_head.font.name = "Times New Roman"
r_head.font.size = DocxPt(14)
r_head.bold = True
r_head.font.color.rgb = DocxRGBColor(31, 73, 125)
p_head.paragraph_format.space_before = DocxPt(10)
p_head.paragraph_format.space_after = DocxPt(8)

p_intro = doc.add_paragraph()
r_intro = p_intro.add_run(
    "To substantiate the methodological superiority of the proposed framework over the baseline literature, "
    "comparative empirical evaluations were conducted. The graphical visualizations below demonstrate the accuracy "
    "advancement achieved over the Base Paper (Bello-Orgaz et al., 2026), the multi-metric balance across models, "
    "the passive smartphone feature modality contribution, and the ensemble meta-learner weight distribution."
)
r_intro.font.name = "Times New Roman"
r_intro.font.size = DocxPt(10)
p_intro.paragraph_format.space_after = DocxPt(12)

# Figure 2: Bar Chart
p_img1 = doc.add_paragraph()
p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_img1.add_run().add_picture("c:/Users/DELL/OneDrive/Desktop/R and D/comparison_bar_chart_base_vs_proposed.png", width=DocxInches(6.2))

p_cap1 = doc.add_paragraph()
p_cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_cap1 = p_cap1.add_run("Figure 2: Classification Accuracy Comparison - Base Paper (77.19%) vs. Proposed Models & Stacking Ensemble (89.24%)")
r_cap1.font.name = "Times New Roman"
r_cap1.font.size = DocxPt(9.5)
r_cap1.bold = True
p_cap1.paragraph_format.space_after = DocxPt(14)

# Figure 3: Multi-Metric Grouped Bar Chart
p_img2 = doc.add_paragraph()
p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_img2.add_run().add_picture("c:/Users/DELL/OneDrive/Desktop/R and D/multimetric_comparison_bar_chart.png", width=DocxInches(6.0))

p_cap2 = doc.add_paragraph()
p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_cap2 = p_cap2.add_run("Figure 3: Multi-Metric Evaluation (Accuracy, F1-Score, Precision, Recall, and ROC-AUC) Benchmark")
r_cap2.font.name = "Times New Roman"
r_cap2.font.size = DocxPt(9.5)
r_cap2.bold = True
p_cap2.paragraph_format.space_after = DocxPt(14)

# Add Page Break for Pie Charts
doc.add_page_break()

# Heading for Pie Charts
p_head2 = doc.add_paragraph()
r_head2 = p_head2.add_run("Feature Modality & Ensemble Architecture Distribution (Pie Charts)")
r_head2.font.name = "Times New Roman"
r_head2.font.size = DocxPt(13)
r_head2.bold = True
r_head2.font.color.rgb = DocxRGBColor(31, 73, 125)
p_head2.paragraph_format.space_before = DocxPt(6)
p_head2.paragraph_format.space_after = DocxPt(8)

# Figure 4: Modality Pie Chart
p_img3 = doc.add_paragraph()
p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_img3.add_run().add_picture("c:/Users/DELL/OneDrive/Desktop/R and D/proposed_feature_modality_pie_chart.png", width=DocxInches(5.0))

p_cap3 = doc.add_paragraph()
p_cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_cap3 = p_cap3.add_run("Figure 4: Distribution of Feature Modalities in 100% Smartphone Passive Phenotyping")
r_cap3.font.name = "Times New Roman"
r_cap3.font.size = DocxPt(9.5)
r_cap3.bold = True
p_cap3.paragraph_format.space_after = DocxPt(14)

# Figure 5: Stacking Weights Pie Chart
p_img4 = doc.add_paragraph()
p_img4.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_img4.add_run().add_picture("c:/Users/DELL/OneDrive/Desktop/R and D/ensemble_model_weights_pie_chart.png", width=DocxInches(5.0))

p_cap4 = doc.add_paragraph()
p_cap4.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_cap4 = p_cap4.add_run("Figure 5: Meta-Learner Weight Distribution Across Level-0 Base Classifiers")
r_cap4.font.name = "Times New Roman"
r_cap4.font.size = DocxPt(9.5)
r_cap4.bold = True
p_cap4.paragraph_format.space_after = DocxPt(14)

doc.save(doc_path)
print(f"Successfully appended charts to: {doc_path}")
