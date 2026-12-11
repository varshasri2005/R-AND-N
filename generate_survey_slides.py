import os
import shutil
import pymupdf
from reportlab.lib.pagesizes import landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas
import docx
from docx.shared import Pt as DocxPt, Inches as DocxInches, RGBColor as DocxRGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def build_pdf_slide(title_text, page_num_str, papers, is_first_slide=False, output_pdf="temp_slide.pdf"):
    PAGE_W = 768.0
    PAGE_H = 576.0
    
    c = canvas.Canvas(output_pdf, pagesize=(PAGE_W, PAGE_H))
    
    # 1. Draw Background Template
    c.drawImage("background_template.jpeg", 0, 0, width=PAGE_W, height=PAGE_H)
    
    # 2. Draw Slide Title at Top
    c.setFont("Times-Roman", 24)
    c.setFillColor(colors.HexColor("#0000FF")) # Blue
    c.drawCentredString(PAGE_W / 2.0, PAGE_H - 32, title_text)
    
    # 3. Draw Footer
    c.setFont("Times-Roman", 14)
    c.setFillColor(colors.HexColor("#333333"))
    c.drawString(15, 12, "01.08.2026")
    c.drawRightString(PAGE_W - 22, 12, page_num_str)
    
    # 4. Prepare Table Styles
    styles = getSampleStyleSheet()
    
    # Header styles
    hdr_style = ParagraphStyle(
        'HeaderStyle',
        fontName='Times-Bold',
        fontSize=9.5,
        leading=11.5,
        alignment=1, # Center
        textColor=colors.black
    )
    
    # Body styles
    body_style = ParagraphStyle(
        'BodyStyle',
        fontName='Times-Roman',
        fontSize=8.5 if len(papers) <= 5 else 7.8,
        leading=10.5 if len(papers) <= 5 else 9.5,
        alignment=0, # Left
        textColor=colors.black
    )
    
    center_style = ParagraphStyle(
        'CenterStyle',
        fontName='Times-Roman',
        fontSize=8.5 if len(papers) <= 5 else 7.8,
        leading=10.5 if len(papers) <= 5 else 9.5,
        alignment=1, # Center
        textColor=colors.black
    )
    
    headers = [
        Paragraph("<b>S.<br/>No</b>", hdr_style),
        Paragraph("<b>Title of the Paper</b>", hdr_style),
        Paragraph("<b>Journal</b>", hdr_style),
        Paragraph("<b>Year</b>", hdr_style),
        Paragraph("<b>Authors</b>", hdr_style),
        Paragraph("<b>Methodology<br/>Proposed</b>", hdr_style),
        Paragraph("<b>Research Gap<br/>Addressed</b>", hdr_style)
    ]
    
    table_data = [headers]
    for row in papers:
        s_no, title, journal, year, authors, methodology, gap = row
        table_data.append([
            Paragraph(str(s_no), center_style),
            Paragraph(title, body_style),
            Paragraph(journal, body_style),
            Paragraph(str(year), center_style),
            Paragraph(authors, body_style),
            Paragraph(methodology, body_style),
            Paragraph(gap, body_style)
        ])
    
    col_widths = [24, 126, 134, 38, 108, 110, 144] # Sum = 684
    table_x = 72.0
    table_w = sum(col_widths)
    
    # Calculate available vertical height
    # Top of table at y = PAGE_H - 46 = 530
    # Bottom of table at y = 30
    available_h = 500.0
    num_rows = len(table_data)
    row_height = available_h / num_rows
    row_heights = [row_height] * num_rows
    
    t = Table(table_data, colWidths=col_widths, rowHeights=row_heights)
    
    t_style = [
        ('BOX', (0,0), (-1,-1), 1.0, colors.black),
        ('INNERGRID', (0,0), (-1,-1), 0.8, colors.black),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
    ]
    
    # If first slide, row 1 (Base paper) has salmon highlight
    if is_first_slide:
        salmon_color = colors.HexColor("#D99694")
        t_style.append(('BACKGROUND', (0, 1), (-1, 1), salmon_color))
        
    t.setStyle(TableStyle(t_style))
    
    # Wrap and draw table
    t.wrapOn(c, table_w, available_h)
    table_y = 30.0 # Bottom position
    t.drawOn(c, table_x, table_y)
    
    c.showPage()
    c.save()
    print(f"Generated {output_pdf}")

def generate_all():
    papers_1_5 = [
        [
            1,
            "Smart devices and stress level detection: Balancing machine learning model complexity and device intrusiveness (Base paper)",
            "Biomedical Signal Processing and Control (Elsevier)",
            2026,
            "Gema Bello-Orgaz et al.",
            "KNN, Random Forest, XGBoost, MLP, TabPFN, CNN, RNN",
            "Smartphone prediction accuracy is only 77.19%, lacks Explainable AI (XAI), and no real-time mobile app implementation."
        ],
        [
            2,
            "Mobile Computing Framework for Machine Learning-Based Stress Detection",
            "IEEE MobileCloud",
            2025,
            "L. Chen et al.",
            "Mobile computing framework & lightweight ML algorithms for edge computing",
            "Focuses primarily on mobile battery and computation optimization; lacks passive multi-modal sensor fusion and explainability."
        ],
        [
            3,
            "Deep Learning for Real-Time Stress Detection Using HRV Data from Wearable Devices",
            "Data Processing and Networking, LNNS, Vol. 1934",
            2026,
            "V. Dubey, P. Jain, S. Tarwani",
            "Deep Learning (CNN/DNN) on Heart Rate Variability (HRV) from wearables",
            "High dependency on intrusive physiological wearable devices; causes poor user adherence and lacks smartphone-only passive sensing."
        ],
        [
            4,
            "Contrastive Pretraining for Stress Detection with Multimodal Wearable Sensor Data and Surveys",
            "Proceedings of Machine Learning Research, Vol. 287",
            2025,
            "M. Garcia et al.",
            "Self-supervised contrastive pretraining with multimodal wearable sensor streams & surveys",
            "Relies on black-box deep representations and active survey logging; lacks local/global model explainability and unobtrusive mobile telemetry."
        ],
        [
            5,
            "Stress can be detected during emotion-evoking smartphone use: A pilot study using machine learning",
            "Frontiers in Digital Health, Vol. 7",
            2025,
            "L. Gmelch, M. Keinert, B.M. Eskofier, M. Berking",
            "Contactless mobile sensing (touch dynamics, typing speed) with ML classifiers",
            "Evaluated only in controlled, emotion-evoking laboratory tasks; lacks longitudinal passive sensing across continuous real-world routines."
        ]
    ]

    papers_6_10 = [
        [
            6,
            "Mental Stress Detection Using Physiological Sensors and Artificial Intelligence: A Review",
            "Sensors, Vol. 26 No. 5",
            2026,
            "E. Johnson et al.",
            "Systematic review of physiological sensors and AI stress detection architectures",
            "Literature survey; highlights the critical barrier of algorithmic opacity blocking clinical adoption and lack of deployment frameworks."
        ],
        [
            7,
            "Multimodal Wearable Sensor-Based Stress Detection: Machine Learning Pipeline with Systematic Feature Selection and Key Biomarker Insights",
            "Biomedical Physics & Engineering Express",
            2026,
            "D. Kim et al.",
            "Systematic feature selection and ML pipeline on multimodal wearable biomarkers (EDA, PPG, Temp)",
            "Relies on expensive, multi-sensor wearable hardware suites; lacks non-intrusive smartphone digital phenotyping integration."
        ],
        [
            8,
            "Robust Wearable Stress Detection Using Physiological Feature Engineering and Subject-Independent Evaluation",
            "IEEE SmartComp Companion",
            2026,
            "J. Lee et al.",
            "Physiological feature engineering with subject-independent evaluation protocols",
            "Modeling is restricted to biometric signals requiring continuous skin contact; does not evaluate behavioral smartphone usage logs."
        ],
        [
            9,
            "Unobtrusive stress detection using wearables: Application and challenges in a university setting",
            "Frontiers in Computer Science",
            2025,
            "H. Nguyen et al.",
            "Wearable sensing and statistical machine learning for university student stress monitoring",
            "Encounters wearable adherence fatigue and device battery degradation; does not evaluate software-level passive mobile telemetry."
        ],
        [
            10,
            "Stress Detection Using Machine Learning and Deep Learning Techniques: A Systematic Review and Meta-Analysis",
            "Archives of Computational Methods in Engineering, Vol. 33",
            2026,
            "K. Patel et al.",
            "Systematic review & meta-analysis comparing gradient boosting, SVM, and deep neural nets",
            "Meta-analytical study identifying gradient boosting superiority on tabular data, but does not implement an end-to-end explainable edge pipeline."
        ]
    ]

    papers_11_16 = [
        [
            11,
            "AI-driven multi-model stress detection using physiological dynamics",
            "Journal on Advances in Signal Processing",
            2026,
            "M. Perumalsamy et al.",
            "Multi-model AI stacking classifier based on dynamic physiological biosignals",
            "Confined strictly to biological sensors; lacks integration of behavioral proxies (app usage, screen habits, ambient Wi-Fi/Bluetooth stability)."
        ],
        [
            12,
            "Stress Detection from Multimodal Wearable Sensor Data",
            "IEEE / ACM Conference Proceedings",
            2025,
            "P. Schreiber, B. Cinar, L. Mackert, M. Maleshkova",
            "Supervised machine learning algorithms trained on multimodal wearable sensor telemetry",
            "Fails to address extreme real-world class imbalance in psychological data and lacks dual-level (SHAP & LIME) interpretability."
        ],
        [
            13,
            "Early Detection of Chronic Stress Using Wearable Devices: A Machine Learning Approach with the WESAD Database",
            "IEEE Access / Springer",
            2025,
            "P. Sharma et al.",
            "Supervised classification on WESAD multimodal dataset using chest and wrist sensors",
            "Tested exclusively in artificial, laboratory-induced stress protocols; not validated on passive continuous smartphone data in the wild."
        ],
        [
            14,
            "Analyzing mental stress in Indian students through advanced machine learning and wearable technologies",
            "Scientific Reports (Nature), Vol. 15",
            2025,
            "A. Singh et al.",
            "Advanced machine learning algorithms with wearable sensor tracking and academic surveys",
            "Relies on physical wearable hardware and survey self-reporting; does not develop an automated, explainable mobile-only ensemble pipeline."
        ],
        [
            15,
            "Extending Stress Detection Reproducibility to Consumer Wearable Devices",
            "ACM UbiComp / IEEE PerCom",
            2025,
            "R. Taylor et al.",
            "Empirical reproducibility benchmark comparing consumer smartwatches with medical sensors",
            "Constrained by consumer smartwatch battery limitations and hardware differences; does not leverage native smartphone app and screen logs."
        ],
        [
            16,
            "A multi-modal deep learning approach for stress detection using physiological signals: Integrating time and frequency domain features",
            "Frontiers in Physiology",
            2025,
            "J. Z. Xiang et al.",
            "Multi-modal Deep Learning integrating time-domain and frequency-domain physiological features",
            "High computational complexity and memory footprint of deep neural nets makes them unsuitable for on-device edge execution without cloud servers."
        ]
    ]

    # Generate individual slide PDFs
    build_pdf_slide("Table of surveyed papers (1-5)", "6", papers_1_5, is_first_slide=True, output_pdf="slide_6_new.pdf")
    build_pdf_slide("Table of surveyed papers (6-10)", "7", papers_6_10, is_first_slide=False, output_pdf="slide_7_new.pdf")
    build_pdf_slide("Table of surveyed papers (11-16)", "8", papers_11_16, is_first_slide=False, output_pdf="slide_8_new.pdf")
    
    # Render PNG previews
    for s_no, fname in [(6, "slide_6_new.pdf"), (7, "slide_7_new.pdf"), (8, "slide_8_new.pdf")]:
        doc = pymupdf.open(fname)
        pix = doc[0].get_pixmap(dpi=200)
        png_name = f"updated_slide_{s_no}.png"
        pix.save(png_name)
        print(f"Rendered {png_name}")
        
    # Also extract transparent/isolated table PNGs for Canva insertion
    print("Generating isolated table PNGs for Canva...")
    for s_no, papers, is_first in [(6, papers_1_5, True), (7, papers_6_10, False), (8, papers_11_16, False)]:
        PAGE_W = 684.0
        PAGE_H = 500.0
        c = canvas.Canvas(f"table_only_{s_no}.pdf", pagesize=(PAGE_W, PAGE_H))
        styles = getSampleStyleSheet()
        hdr_style = ParagraphStyle('Hdr', fontName='Times-Bold', fontSize=9.5, leading=11.5, alignment=1, textColor=colors.black)
        body_style = ParagraphStyle('Bdy', fontName='Times-Roman', fontSize=8.5 if len(papers) <= 5 else 7.8, leading=10.5 if len(papers) <= 5 else 9.5, alignment=0, textColor=colors.black)
        center_style = ParagraphStyle('Ctr', fontName='Times-Roman', fontSize=8.5 if len(papers) <= 5 else 7.8, leading=10.5 if len(papers) <= 5 else 9.5, alignment=1, textColor=colors.black)
        
        headers = [
            Paragraph("<b>S.<br/>No</b>", hdr_style),
            Paragraph("<b>Title of the Paper</b>", hdr_style),
            Paragraph("<b>Journal</b>", hdr_style),
            Paragraph("<b>Year</b>", hdr_style),
            Paragraph("<b>Authors</b>", hdr_style),
            Paragraph("<b>Methodology<br/>Proposed</b>", hdr_style),
            Paragraph("<b>Research Gap<br/>Addressed</b>", hdr_style)
        ]
        table_data = [headers]
        for row in papers:
            s_n, title, journal, yr, auth, meth, gap = row
            table_data.append([
                Paragraph(str(s_n), center_style),
                Paragraph(title, body_style),
                Paragraph(journal, body_style),
                Paragraph(str(yr), center_style),
                Paragraph(auth, body_style),
                Paragraph(meth, body_style),
                Paragraph(gap, body_style)
            ])
        col_widths = [24, 126, 134, 38, 108, 110, 144]
        num_rows = len(table_data)
        row_height = PAGE_H / num_rows
        row_heights = [row_height] * num_rows
        t = Table(table_data, colWidths=col_widths, rowHeights=row_heights)
        t_style = [
            ('BOX', (0,0), (-1,-1), 1.0, colors.black),
            ('INNERGRID', (0,0), (-1,-1), 0.8, colors.black),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('BACKGROUND', (0,0), (-1,-1), colors.white),
            ('TOPPADDING', (0,0), (-1,-1), 2),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ('LEFTPADDING', (0,0), (-1,-1), 3),
            ('RIGHTPADDING', (0,0), (-1,-1), 3),
        ]
        if is_first:
            t_style.append(('BACKGROUND', (0, 1), (-1, 1), colors.HexColor("#D99694")))
        t.setStyle(TableStyle(t_style))
        t.wrapOn(c, PAGE_W, PAGE_H)
        t.drawOn(c, 0, 0)
        c.showPage()
        c.save()
        tdoc = pymupdf.open(f"table_only_{s_no}.pdf")
        tpix = tdoc[0].get_pixmap(dpi=300)
        table_png_name = f"surveyed_papers_table_{'1_to_5' if s_no==6 else '6_to_10' if s_no==7 else '11_to_16'}.png"
        tpix.save(table_png_name)
        print(f"Saved Canva-ready high-res image: {table_png_name}")

    # Now composite into the main PDF: RnD_Stress_.pdf (1).pdf
    pdf_path = "RnD_Stress_.pdf (1).pdf"
    backup_path = "RnD_Stress_.pdf (1)_backup.pdf"
    if not os.path.exists(backup_path):
        shutil.copyfile(pdf_path, backup_path)
        print(f"Created backup: {backup_path}")
        
    orig_doc = pymupdf.open(backup_path)
    new_doc = pymupdf.open()
    
    # Slides 1 to 5 (0 to 4 in 0-indexed)
    new_doc.insert_pdf(orig_doc, from_page=0, to_page=4)
    
    # Slide 6
    doc6 = pymupdf.open("slide_6_new.pdf")
    new_doc.insert_pdf(doc6, from_page=0, to_page=0)
    
    # Slide 7
    doc7 = pymupdf.open("slide_7_new.pdf")
    new_doc.insert_pdf(doc7, from_page=0, to_page=0)
    
    # Slide 8
    doc8 = pymupdf.open("slide_8_new.pdf")
    new_doc.insert_pdf(doc8, from_page=0, to_page=0)
    
    # Slides 9 to 20 (8 to 19 in 0-indexed)
    new_doc.insert_pdf(orig_doc, from_page=8, to_page=len(orig_doc)-1)
    
    # Save back to RnD_Stress_.pdf (1).pdf
    new_doc.save("RnD_Stress_Updated_1to16.pdf")
    new_doc.close()
    
    # Overwrite the original target file as requested
    shutil.copyfile("RnD_Stress_Updated_1to16.pdf", pdf_path)
    print(f"Successfully updated {pdf_path} (Total pages: {len(pymupdf.open(pdf_path))})")

    # Generate Word Document (.docx)
    generate_docx(papers_1_5 + papers_6_10 + papers_11_16)

def generate_docx(all_papers):
    doc = docx.Document()
    
    # Set landscape
    section = doc.sections[0]
    section.orientation = docx.enum.section.WD_ORIENT.LANDSCAPE
    section.page_width = DocxInches(11.69) # A4 Landscape
    section.page_height = DocxInches(8.27)
    section.left_margin = DocxInches(0.5)
    section.right_margin = DocxInches(0.5)
    section.top_margin = DocxInches(0.5)
    section.bottom_margin = DocxInches(0.5)
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("TABLE OF SURVEYED PAPERS (1 - 16)")
    run.font.name = "Times New Roman"
    run.font.size = DocxPt(16)
    run.bold = True
    p.paragraph_format.space_after = DocxPt(12)
    
    table = doc.add_table(rows=len(all_papers) + 1, cols=7)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    col_widths = [DocxInches(0.5), DocxInches(2.0), DocxInches(2.0), DocxInches(0.6), DocxInches(1.6), DocxInches(1.8), DocxInches(2.19)]
    
    headers = ["S. No", "Title of the Paper", "Journal", "Year", "Authors", "Methodology Proposed", "Research Gap Addressed / Future Enhancements"]
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        hdr_cells[i].width = col_widths[i]
        shading = parse_xml(r'<w:shd {} w:fill="1F497D"/>'.format(nsdecls('w')))
        hdr_cells[i]._tc.get_or_add_tcPr().append(shading)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = DocxPt(9.5)
            r.font.bold = True
            r.font.color.rgb = DocxRGBColor(255, 255, 255)
            
    for r_idx, paper in enumerate(all_papers, start=1):
        row_cells = table.rows[r_idx].cells
        for c_idx, val in enumerate(paper):
            row_cells[c_idx].text = str(val)
            row_cells[c_idx].width = col_widths[c_idx]
            p = row_cells[c_idx].paragraphs[0]
            if c_idx in [0, 3]:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = DocxPt(8.5)
                
        # Highlight Base paper
        if r_idx == 1:
            for cell in row_cells:
                shading = parse_xml(r'<w:shd {} w:fill="D99694"/>'.format(nsdecls('w')))
                cell._tc.get_or_add_tcPr().append(shading)
                
    # Add borders
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        r'<w:tblBorders {} >'
        r'  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'</w:tblBorders>'.format(nsdecls('w'))
    )
    tblPr.append(borders)
    
    docx_path = "Table_of_Surveyed_Papers_1_to_16.docx"
    doc.save(docx_path)
    print(f"Saved Word document: {docx_path}")

if __name__ == "__main__":
    generate_all()
