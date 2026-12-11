import os
import sys
import subprocess

# Ensure python-pptx is installed
try:
    import pptx
except ImportError:
    print("Installing python-pptx...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-pptx"])
    import pptx

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_final_presentation():
    prs = Presentation()
    
    # 16:9 Widescreen layout
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # KEC College Green & Blue Theme Colors
    KEC_GREEN = RGBColor(76, 154, 42)      # Kongu Engineering College Green
    KEC_DARK_BLUE = RGBColor(12, 35, 64)   # Dark Blue for main text / titles
    LIGHT_GRAY = RGBColor(245, 247, 250)   # Background color
    DARK_GRAY = RGBColor(60, 60, 60)       # Body text color
    WHITE = RGBColor(255, 255, 255)
    TEAL = RGBColor(0, 150, 136)           # Secondary accent
    
    slide_layout = prs.slide_layouts[6] # Blank slide layout

    def apply_background(slide, color=LIGHT_GRAY):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_college_branding(slide, title_text):
        # 1. Left green curved-mimic accent bar (from College Template)
        accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.4), Inches(7.5))
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = KEC_GREEN
        accent_bar.line.color.rgb = KEC_GREEN
        
        # 2. Main title text
        txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.3), Inches(11.5), Inches(0.8))
        tf = txBox.text_frame
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = KEC_DARK_BLUE
        p.font.name = "Arial"
        
        # 3. Horizontal green separator line
        sep_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.1), Inches(11.5), Inches(0.04))
        sep_line.fill.solid()
        sep_line.fill.fore_color.rgb = KEC_GREEN
        sep_line.line.color.rgb = KEC_GREEN
        
        # 4. Footer branding
        footer_tx = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(11.5), Inches(0.35))
        ftf = footer_tx.text_frame
        fp = ftf.paragraphs[0]
        fp.text = "KONGU ENGINEERING COLLEGE  |  DEPARTMENT OF CT-PG"
        fp.font.size = Pt(10)
        fp.font.color.rgb = KEC_GREEN
        fp.font.name = "Arial"

    # ==============================================================================
    # SLIDE 1: Title Slide (KEC College Template Style)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide, color=WHITE)
    
    # Green Sidebar on the Left
    left_sidebar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(3.0), Inches(7.5))
    left_sidebar.fill.solid()
    left_sidebar.fill.fore_color.rgb = KEC_GREEN
    left_sidebar.line.color.rgb = KEC_GREEN
    
    # Sidebar Text (KONGU ENGINEERING COLLEGE rotated vertically mimic)
    side_tx = slide.shapes.add_textbox(Inches(0.2), Inches(2.0), Inches(2.6), Inches(4.0))
    stf = side_tx.text_frame
    stf.word_wrap = True
    sp = stf.paragraphs[0]
    sp.text = "KONGU\nENGINEERING\nCOLLEGE"
    sp.alignment = PP_ALIGN.CENTER
    sp.font.size = Pt(24)
    sp.font.bold = True
    sp.font.color.rgb = WHITE
    
    # Institution Logo Placeholder text box on right
    logo_box = slide.shapes.add_textbox(Inches(3.5), Inches(0.5), Inches(9.333), Inches(0.8))
    lp = logo_box.text_frame.paragraphs[0]
    lp.text = "KONGU ENGINEERING COLLEGE (Autonomous)\nDEPARTMENT OF COMPUTER TECHNOLOGY - PG"
    lp.alignment = PP_ALIGN.CENTER
    lp.font.size = Pt(18)
    lp.font.bold = True
    lp.font.color.rgb = KEC_DARK_BLUE
    
    # Main project title
    title_box = slide.shapes.add_textbox(Inches(3.5), Inches(1.8), Inches(9.333), Inches(2.2))
    ttf = title_box.text_frame
    ttf.word_wrap = True
    tp = ttf.paragraphs[0]
    tp.text = "SMARTPHONE-BASED STRESS PREDICTION IN ADULTS USING STACKING ENSEMBLES AND EXPLAINABLE AI"
    tp.alignment = PP_ALIGN.CENTER
    tp.font.size = Pt(28)
    tp.font.bold = True
    tp.font.color.rgb = KEC_DARK_BLUE
    
    sub_p = ttf.add_paragraph()
    sub_p.text = "M.Sc (Software Systems)  |  22ISP71-Project Work -I"
    sub_p.alignment = PP_ALIGN.CENTER
    sub_p.font.size = Pt(16)
    sub_p.font.color.rgb = KEC_GREEN
    
    # Presenter & Guide info
    info_box = slide.shapes.add_textbox(Inches(3.5), Inches(4.5), Inches(9.333), Inches(2.0))
    itf = info_box.text_frame
    ip1 = itf.paragraphs[0]
    ip1.text = "Presented By:                                                 Guided By:"
    ip1.alignment = PP_ALIGN.CENTER
    ip1.font.size = Pt(15)
    ip1.font.bold = True
    ip1.font.color.rgb = KEC_DARK_BLUE
    
    ip2 = itf.add_paragraph()
    ip2.text = "Varshasri K (Reg No: 23ISR060)                           Dr. C.Jamunadevi"
    ip2.alignment = PP_ALIGN.CENTER
    ip2.font.size = Pt(14)
    ip2.font.color.rgb = KEC_DARK_BLUE
    
    ip3 = itf.add_paragraph()
    ip3.text = "M.Sc (Software Systems)                                 Assistant Professor(SLG), CT-PG"
    ip3.alignment = PP_ALIGN.CENTER
    ip3.font.size = Pt(13)
    ip3.font.color.rgb = KEC_GREEN

    # ==============================================================================
    # SLIDE 2: Problem Statement
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Problem Statement")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    pp1 = ctf.paragraphs[0]
    pp1.text = "• Stress is a growing mental health concern that severely impacts daily lives and leads to chronic health issues."
    pp1.font.size = Pt(18)
    pp1.font.color.rgb = DARK_GRAY
    pp1.space_after = Pt(20)
    
    pp2 = ctf.add_paragraph()
    pp2.text = "• Existing stress detection methods depend on highly intrusive and expensive wearable devices (e.g., chest straps, wristbands) which are uncomfortable for continuous daily wear."
    pp2.font.size = Pt(18)
    pp2.font.color.rgb = DARK_GRAY
    pp2.space_after = Pt(20)
    
    pp3 = ctf.add_paragraph()
    pp3.text = "• Smartphone passive sensing offers a non-intrusive alternative but historically exhibits lower prediction accuracy (~77%) and lacks interpretability."
    pp3.font.size = Pt(18)
    pp3.font.color.rgb = DARK_GRAY

    # ==============================================================================
    # SLIDE 3: Introduction
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Introduction to Smartphone Passive Sensing")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.4), Inches(11.333), Inches(5.0))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    ip1 = ctf.paragraphs[0]
    ip1.text = "• Stress detection via smartphones leverages passive sensing to capture behavioral, environmental, and physiological indicators."
    ip1.font.size = Pt(16)
    ip1.font.color.rgb = DARK_GRAY
    ip1.space_after = Pt(10)
    
    ip2 = ctf.add_paragraph()
    ip2.text = "Smartphone passive sensors collect continuous real-world data across various dimensions:"
    ip2.font.size = Pt(16)
    ip2.font.bold = True
    ip2.font.color.rgb = KEC_DARK_BLUE
    ip2.space_after = Pt(8)
    
    ip3 = ctf.add_paragraph()
    ip3.text = "  • Screen Activity: Daily screen hours, unlock frequency, app switches.\n  • Social & Communication: Call duration, SMS count, typing speed.\n  • Physical Activity: Step count, activity duration, accelerometer data.\n  • Spatial-Temporal Mobility: GPS location variance, distance travelled.\n  • Environmental Context: Ambient noise level, WiFi connection count."
    ip3.font.size = Pt(15)
    ip3.font.color.rgb = DARK_GRAY
    ip3.space_after = Pt(10)
    
    ip4 = ctf.add_paragraph()
    ip4.text = "• The proposed work applies optimized machine learning (XGBoost, LightGBM, CatBoost) and Explainable AI (SHAP/LIME) on smartphone sensor data to predict stress levels without wearable devices."
    ip4.font.size = Pt(16)
    ip4.font.color.rgb = DARK_GRAY

    # ==============================================================================
    # SLIDE 4: Objectives
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Objectives")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    op1 = ctf.paragraphs[0]
    op1.text = "• Analyze the trade-off between device intrusiveness and stress prediction performance."
    op1.font.size = Pt(18)
    op1.font.color.rgb = DARK_GRAY
    op1.space_after = Pt(14)
    
    op2 = ctf.add_paragraph()
    op2.text = "• Replicate the base research paper's models using smartphone and wearable data."
    op2.font.size = Pt(18)
    op2.font.color.rgb = DARK_GRAY
    op2.space_after = Pt(14)
    
    op3 = ctf.add_paragraph()
    op3.text = "• Implement optimized ML models (XGBoost, LightGBM, CatBoost) and stacking ensemble techniques."
    op3.font.size = Pt(18)
    op3.font.color.rgb = DARK_GRAY
    op3.space_after = Pt(14)
    
    op4 = ctf.add_paragraph()
    op4.text = "• Integrate Explainable AI (SHAP and LIME) to provide model transparency and feature importance."
    op4.font.size = Pt(18)
    op4.font.color.rgb = DARK_GRAY
    op4.space_after = Pt(14)
    
    op5 = ctf.add_paragraph()
    op5.text = "• Design a lightweight, real-time stress prediction framework suitable for mobile deployment."
    op5.font.size = Pt(18)
    op5.font.color.rgb = DARK_GRAY

    # ==============================================================================
    # SLIDE 5: Literature Survey (Base Paper Benchmarks)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Literature Survey: Base Paper Benchmarks")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    lsp1 = ctf.paragraphs[0]
    lsp1.text = "• Base Paper: 'Smart devices and stress level detection: Balancing machine learning model complexity and device intrusiveness' (Biomedical Signal Processing and Control, Elsevier, 2026)"
    lsp1.font.size = Pt(18)
    lsp1.font.bold = True
    lsp1.font.color.rgb = KEC_DARK_BLUE
    lsp1.space_after = Pt(15)
    
    lsp2 = ctf.add_paragraph()
    lsp2.text = "• Overall Performance Benchmarks (F1-Scores):"
    lsp2.font.size = Pt(18)
    lsp2.font.bold = True
    lsp2.font.color.rgb = DARK_GRAY
    lsp2.space_after = Pt(10)
    
    lsp3 = ctf.add_paragraph()
    lsp3.text = "  • Smartphone (StudentLife Dataset - KNN Model): 77.19% Accuracy / F1-Score\n  • Wristband (Empatica E4 - TabPFN Model): 98.86% F1-Score\n  • Chest Strap (RespiBAN - TabPFN Model): 100.00% F1-Score"
    lsp3.font.size = Pt(16)
    lsp3.font.color.rgb = DARK_GRAY
    lsp3.space_after = Pt(15)
    
    lsp4 = ctf.add_paragraph()
    lsp4.text = "• Finding: Aggregated passive sensor features significantly outperform time-series window features across all model architectures."
    lsp4.font.size = Pt(18)
    lsp4.font.color.rgb = DARK_GRAY

    # ==============================================================================
    # SLIDE 6: Table of Surveyed Papers (1-5)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Table of Surveyed Papers (1-5)")
    
    rows, cols = 6, 7
    left, top, width, height = Inches(0.5), Inches(1.3), Inches(12.333), Inches(5.3)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    
    table.columns[0].width = Inches(0.5)
    table.columns[1].width = Inches(2.3)
    table.columns[2].width = Inches(2.2)
    table.columns[3].width = Inches(0.7)
    table.columns[4].width = Inches(1.9)
    table.columns[5].width = Inches(2.1)
    table.columns[6].width = Inches(2.633)
    
    headers = ["S.No", "Title of the Paper", "Journal", "Year", "Authors", "Methodology Proposed", "Research Gap Addressed"]
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = KEC_DARK_BLUE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
    papers_1_5 = [
        ["1", "Smart devices and stress level detection: Balancing machine learning model complexity and device intrusiveness (Base paper)", "Biomedical Signal Processing and Control (Elsevier)", "2026", "Gema Bello-Orgaz et al.", "KNN, Random Forest, XGBoost, MLP, TabPFN, CNN, RNN", "Smartphone prediction accuracy is only 77.19%, lacks Explainable AI (XAI), and no real-time mobile app implementation."],
        ["2", "Mobile Computing Framework for Machine Learning-Based Stress Detection", "IEEE MobileCloud", "2025", "L. Chen et al.", "Mobile computing framework & lightweight ML algorithms for edge computing", "Focuses primarily on mobile battery and computation optimization; lacks passive multi-modal sensor fusion and explainability."],
        ["3", "Deep Learning for Real-Time Stress Detection Using HRV Data from Wearable Devices", "Data Processing and Networking, LNNS, Vol. 1934", "2026", "V. Dubey, P. Jain, S. Tarwani", "Deep Learning (CNN/DNN) on Heart Rate Variability (HRV) from wearables", "High dependency on intrusive physiological wearable devices; causes poor user adherence and lacks smartphone-only passive sensing."],
        ["4", "Contrastive Pretraining for Stress Detection with Multimodal Wearable Sensor Data and Surveys", "Proceedings of Machine Learning Research, Vol. 287", "2025", "M. Garcia et al.", "Self-supervised contrastive pretraining with multimodal wearable sensor streams & surveys", "Relies on black-box deep representations and active survey logging; lacks local/global model explainability and unobtrusive mobile telemetry."],
        ["5", "Stress can be detected during emotion-evoking smartphone use: A pilot study using machine learning", "Frontiers in Digital Health, Vol. 7", "2025", "L. Gmelch, M. Keinert, B.M. Eskofier, M. Berking", "Contactless mobile sensing (touch dynamics, typing speed) with ML classifiers", "Evaluated only in controlled, emotion-evoking laboratory tasks; lacks longitudinal passive sensing across continuous real-world routines."]
    ]
    
    for r_idx, row in enumerate(papers_1_5, start=1):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            if r_idx == 1:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(217, 150, 148) # Salmon Base Paper highlight
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(8.5)
            p.font.color.rgb = DARK_GRAY
            if c_idx in [0, 3]:
                p.alignment = PP_ALIGN.CENTER

    # ==============================================================================
    # SLIDE 7: Table of Surveyed Papers (6-10)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Table of Surveyed Papers (6-10)")
    
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(0.5)
    table.columns[1].width = Inches(2.3)
    table.columns[2].width = Inches(2.2)
    table.columns[3].width = Inches(0.7)
    table.columns[4].width = Inches(1.9)
    table.columns[5].width = Inches(2.1)
    table.columns[6].width = Inches(2.633)
    
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = KEC_DARK_BLUE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
    papers_6_10 = [
        ["6", "Mental Stress Detection Using Physiological Sensors and Artificial Intelligence: A Review", "Sensors, Vol. 26 No. 5", "2026", "E. Johnson et al.", "Systematic review of physiological sensors and AI stress detection architectures", "Literature survey; highlights the critical barrier of algorithmic opacity blocking clinical adoption and lack of deployment frameworks."],
        ["7", "Multimodal Wearable Sensor-Based Stress Detection: Machine Learning Pipeline with Systematic Feature Selection and Key Biomarker Insights", "Biomedical Physics & Engineering Express", "2026", "D. Kim et al.", "Systematic feature selection and ML pipeline on multimodal wearable biomarkers (EDA, PPG, Temp)", "Relies on expensive, multi-sensor wearable hardware suites; lacks non-intrusive smartphone digital phenotyping integration."],
        ["8", "Robust Wearable Stress Detection Using Physiological Feature Engineering and Subject-Independent Evaluation", "IEEE SmartComp Companion", "2026", "J. Lee et al.", "Physiological feature engineering with subject-independent evaluation protocols", "Modeling is restricted to biometric signals requiring continuous skin contact; does not evaluate behavioral smartphone usage logs."],
        ["9", "Unobtrusive stress detection using wearables: Application and challenges in a university setting", "Frontiers in Computer Science", "2025", "H. Nguyen et al.", "Wearable sensing and statistical machine learning for university student stress monitoring", "Encounters wearable adherence fatigue and device battery degradation; does not evaluate software-level passive mobile telemetry."],
        ["10", "Stress Detection Using Machine Learning and Deep Learning Techniques: A Systematic Review and Meta-Analysis", "Archives of Computational Methods in Engineering, Vol. 33", "2026", "K. Patel et al.", "Systematic review & meta-analysis comparing gradient boosting, SVM, and deep neural nets", "Meta-analytical study identifying gradient boosting superiority on tabular data, but does not implement an end-to-end explainable edge pipeline."]
    ]
    
    for r_idx, row in enumerate(papers_6_10, start=1):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(8.5)
            p.font.color.rgb = DARK_GRAY
            if c_idx in [0, 3]:
                p.alignment = PP_ALIGN.CENTER

    # ==============================================================================
    # SLIDE 8: Table of Surveyed Papers (11-16)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Table of Surveyed Papers (11-16)")
    
    rows_s8 = 7 # 1 header + 6 rows
    table_shape = slide.shapes.add_table(rows_s8, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(0.5)
    table.columns[1].width = Inches(2.3)
    table.columns[2].width = Inches(2.2)
    table.columns[3].width = Inches(0.7)
    table.columns[4].width = Inches(1.9)
    table.columns[5].width = Inches(2.1)
    table.columns[6].width = Inches(2.633)
    
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = KEC_DARK_BLUE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
    papers_11_16 = [
        ["11", "AI-driven multi-model stress detection using physiological dynamics", "Journal on Advances in Signal Processing", "2026", "M. Perumalsamy et al.", "Multi-model AI stacking classifier based on dynamic physiological biosignals", "Confined strictly to biological sensors; lacks integration of behavioral proxies (app usage, screen habits, ambient Wi-Fi/Bluetooth stability)."],
        ["12", "Stress Detection from Multimodal Wearable Sensor Data", "IEEE / ACM Conference Proceedings", "2025", "P. Schreiber, B. Cinar, L. Mackert, M. Maleshkova", "Supervised machine learning algorithms trained on multimodal wearable sensor telemetry", "Fails to address extreme real-world class imbalance in psychological data and lacks dual-level (SHAP & LIME) interpretability."],
        ["13", "Early Detection of Chronic Stress Using Wearable Devices: A Machine Learning Approach with the WESAD Database", "IEEE Access / Springer", "2025", "P. Sharma et al.", "Supervised classification on WESAD multimodal dataset using chest and wrist sensors", "Tested exclusively in artificial, laboratory-induced stress protocols; not validated on passive continuous smartphone data in the wild."],
        ["14", "Analyzing mental stress in Indian students through advanced machine learning and wearable technologies", "Scientific Reports (Nature), Vol. 15", "2025", "A. Singh et al.", "Advanced machine learning algorithms with wearable sensor tracking and academic surveys", "Relies on physical wearable hardware and survey self-reporting; does not develop an automated, explainable mobile-only ensemble pipeline."],
        ["15", "Extending Stress Detection Reproducibility to Consumer Wearable Devices", "ACM UbiComp / IEEE PerCom", "2025", "R. Taylor et al.", "Empirical reproducibility benchmark comparing consumer smartwatches with medical sensors", "Constrained by consumer smartwatch battery limitations and hardware differences; does not leverage native smartphone app and screen logs."],
        ["16", "A multi-modal deep learning approach for stress detection using physiological signals: Integrating time and frequency domain features", "Frontiers in Physiology", "2025", "J. Z. Xiang et al.", "Multi-modal Deep Learning integrating time-domain and frequency-domain physiological features", "High computational complexity and memory footprint of deep neural nets makes them unsuitable for on-device edge execution without cloud servers."]
    ]
    
    for r_idx, row in enumerate(papers_11_16, start=1):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(8.0)
            p.font.color.rgb = DARK_GRAY
            if c_idx in [0, 3]:
                p.alignment = PP_ALIGN.CENTER

    # ==============================================================================
    # SLIDE 9: Dataset Description (Dataset 1 & 2 only)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Dataset Description")
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(6.0), Inches(5.3))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    dp1 = ctf.paragraphs[0]
    dp1.text = "• Dataset 1: StudentLife Dataset\n  - Tracks student passive sensor variables (location variance, screen hours, step count, audio classification, sleep)."
    dp1.font.size = Pt(15)
    dp1.font.color.rgb = DARK_GRAY
    dp1.space_after = Pt(10)
    
    dp2 = ctf.add_paragraph()
    dp2.text = "• Dataset 2: Smartphone Stress Dataset\n  - Mapped passive smartphone sensing feature logs to daily user-reported stress levels."
    dp2.font.size = Pt(15)
    dp2.font.color.rgb = DARK_GRAY
    dp2.space_after = Pt(10)
    
    dp3 = ctf.add_paragraph()
    dp3.text = "• Preprocessing Pipeline:\n  - Cleaned user logs for 'u09' and 'u13'.\n  - Removed zero-variance columns (reduced to 865 columns).\n  - Deduplicated rows (removed 593 rows)."
    dp3.font.size = Pt(14)
    dp3.font.color.rgb = DARK_GRAY
    
    # Table on right
    rows, cols = 5, 2
    left, top, width, height = Inches(6.8), Inches(1.8), Inches(6.0), Inches(3.5)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(3.5)
    table.columns[1].width = Inches(2.5)
    
    dataset_properties = [
        ("Dataset Property", "Details / Values"),
        ("Total Active Records", "6,843 logs"),
        ("Features Extracted", "865 active columns"),
        ("Active Student Cohort", "49 users"),
        ("Target Output Classes", "3 levels (0: Low, 1: Med, 2: High)")
    ]
    
    for r_idx, (prop, val) in enumerate(dataset_properties):
        cell_p = table.cell(r_idx, 0)
        cell_v = table.cell(r_idx, 1)
        cell_p.text = prop
        cell_v.text = val
        if r_idx == 0:
            cell_p.fill.solid()
            cell_p.fill.fore_color.rgb = KEC_DARK_BLUE
            cell_v.fill.solid()
            cell_v.fill.fore_color.rgb = KEC_DARK_BLUE
            cell_p.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_v.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_p.text_frame.paragraphs[0].font.bold = True
            cell_v.text_frame.paragraphs[0].font.bold = True
        else:
            cell_p.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_v.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_p.text_frame.paragraphs[0].font.size = Pt(13)
            cell_v.text_frame.paragraphs[0].font.size = Pt(13)

    # ==============================================================================
    # SLIDE 10: Proposed Methodology
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Proposed Methodology")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(5.0))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    pm_bullets = [
        "• Dataset Collection: Gathered continuous student lifestyle sensor matrices.",
        "• Data Preprocessing: Imputed missing values via median, applied RobustScaler, and executed SMOTE.",
        "• Feature Engineering: Aggregated daily statistics, screen locks, and spatial variables.",
        "• Feature Selection: Used SelectKBest and recursive feature elimination (RFE) to identify top predictors.",
        "• Stacking Ensemble: Combined tree-boosting algorithms (RF, ExtraTrees, XGBoost, LightGBM) inside a meta-classifier structure.",
        "• Hyperparameter Optimization: Tuned hyperparameters via K-fold cross-validation and Optuna.",
        "• Explainable AI (XAI): Applied SHAP for global feature importance and LIME for local instance prediction explainability."
    ]
    
    for idx, bullet in enumerate(pm_bullets):
        p = ctf.paragraphs[0] if idx == 0 else ctf.add_paragraph()
        p.text = bullet
        p.font.size = Pt(16)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(10)

    # ==============================================================================
    # SLIDE 11: Proposed Methodology Workflow Flowchart
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Proposed Stacking Methodology Flow")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(5.0))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    flow_steps = [
        "1. Raw Dataset Loading: Unpack aggregated StudentLife pickle matrices dynamically.",
        "2. Cleaning & Filtering: Prune zero-variance columns (1,383 -> 865) and remove duplicates.",
        "3. Outlier Scaling & Split: Apply RobustScaler and execute stratified 80/20 train-test splits.",
        "4. SMOTE Resampling: Resolve severe class imbalances in the training split.",
        "5. Ensemble Training: Fit RF, ExtraTrees, XGBoost, and LightGBM base models in parallel.",
        "6. Stacking & Meta-learner: Use predictions as inputs to LightGBM Meta-Learner for final stress outputs."
    ]
    
    for idx, step in enumerate(flow_steps):
        p = ctf.paragraphs[0] if idx == 0 else ctf.add_paragraph()
        p.text = step
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = KEC_DARK_BLUE
        p.space_after = Pt(12)

    # ==============================================================================
    # SLIDE 12: Stacking Ensemble Architecture
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Stacking Ensemble Model Architecture")
    
    # Layer 1 Base models
    base_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.0), Inches(4.5))
    btf = base_box.text_frame
    btf.word_wrap = True
    bp = btf.paragraphs[0]
    bp.text = "🚀 Layer 1: Base Estimators\n"
    bp.font.size = Pt(20)
    bp.font.bold = True
    bp.font.color.rgb = KEC_DARK_BLUE
    
    bp_items = [
        "• Random Forest (RF): Tree bagging optimization.",
        "• Extra Trees (ET): Enhanced variance reduction.",
        "• XGBoost (XGB): Regularized gradient boosting.",
        "• LightGBM (LGB): Leaf-wise split optimization."
    ]
    for item in bp_items:
        bp_i = btf.add_paragraph()
        bp_i.text = item
        bp_i.font.size = Pt(15)
        bp_i.font.color.rgb = DARK_GRAY
        bp_i.space_after = Pt(8)
        
    # Layer 2 Meta model
    meta_box = slide.shapes.add_textbox(Inches(7.0), Inches(1.8), Inches(5.333), Inches(4.5))
    mtf = meta_box.text_frame
    mtf.word_wrap = True
    mp = mtf.paragraphs[0]
    mp.text = "🏆 Layer 2: Meta-Learner\n"
    mp.font.size = Pt(20)
    mp.font.bold = True
    mp.font.color.rgb = KEC_GREEN
    
    mp_desc = mtf.add_paragraph()
    mp_desc.text = "• Meta Model: LightGBM Meta-Learner."
    mp_desc.font.size = Pt(16)
    mp_desc.font.bold = True
    mp_desc.font.color.rgb = DARK_GRAY
    mp_desc.space_after = Pt(12)
    
    mp_bullet = mtf.add_paragraph()
    mp_bullet.text = "• Mechanics: Collects out-of-fold probability outputs from Layer 1 models, training a meta-model to compute final prediction values.\n• Overcomes single-model classification noise and prevents overfitting."
    mp_bullet.font.size = Pt(15)
    mp_bullet.font.color.rgb = DARK_GRAY

    # ==============================================================================
    # SLIDE 13: Tools & Technologies
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Tools & Technologies")
    
    rows, cols = 7, 2
    left, top, width, height = Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(6.833)
    
    tool_data = [
        ("Development Category", "Tool / Technology Selected"),
        ("Programming Language", "Python 3.11 / Python 3.10"),
        ("Data Manipulation & Prep", "Pandas, NumPy, Pickle, RobustScaler"),
        ("Machine Learning Framework", "Scikit-Learn, LightGBM, XGBoost"),
        ("Oversampling / Class Balance", "Imbalanced-learn (SMOTE API)"),
        ("Development Environment", "Google Colab Pro notebook workspace"),
        ("Metrics & Visualization", "Matplotlib, Seaborn, Classification Report API")
    ]
    
    for r_idx, (cat, val) in enumerate(tool_data):
        cell_c = table.cell(r_idx, 0)
        cell_v = table.cell(r_idx, 1)
        cell_c.text = cat
        cell_v.text = val
        if r_idx == 0:
            cell_c.fill.solid()
            cell_c.fill.fore_color.rgb = KEC_DARK_BLUE
            cell_v.fill.solid()
            cell_v.fill.fore_color.rgb = KEC_DARK_BLUE
            cell_c.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_v.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_c.text_frame.paragraphs[0].font.bold = True
            cell_v.text_frame.paragraphs[0].font.bold = True
        else:
            cell_c.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_v.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_c.text_frame.paragraphs[0].font.size = Pt(13)
            cell_v.text_frame.paragraphs[0].font.size = Pt(13)

    # ==============================================================================
    # SLIDE 14: Evaluation Metrics
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Evaluation Metrics")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    ep1 = ctf.paragraphs[0]
    ep1.text = "• Box/Test Accuracy: Overall proportion of correctly predicted stress level logs."
    ep1.font.size = Pt(18)
    ep1.font.color.rgb = DARK_GRAY
    ep1.space_after = Pt(12)
    
    ep2 = ctf.add_paragraph()
    ep2.text = "• Macro F1-Score: Computes harmonic mean of precision and recall independently per stress category to ensure balanced performance evaluation."
    ep2.font.size = Pt(18)
    ep2.font.color.rgb = DARK_GRAY
    ep2.space_after = Pt(12)
    
    ep3 = ctf.add_paragraph()
    ep3.text = "• Precision: Accuracy of identifying true stress conditions over total positive calls."
    ep3.font.size = Pt(18)
    ep3.font.color.rgb = DARK_GRAY
    ep3.space_after = Pt(12)
    
    ep4 = ctf.add_paragraph()
    ep4.text = "• Recall: Sensitivity of detecting all positive stress conditions from actual occurrences."
    ep4.font.size = Pt(18)
    ep4.font.color.rgb = DARK_GRAY

    # ==============================================================================
    # SLIDE 15: Experimental & Training Parameters
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Experimental & Training Parameters")
    
    rows, cols = 7, 2
    left, top, width, height = Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(6.833)
    
    param_data = [
        ("Training Parameter", "Value Configured"),
        ("Cross-Validation Split folds", "5-Fold CV"),
        ("Validation Holdout Split", "80% Training / 20% Testing"),
        ("SMOTE Random Seed State", "42"),
        ("Base Learners Trees Count", "300 estimators"),
        ("Max Depth limit", "20 layers"),
        ("Inference Environment", "Google Colab Pro runtime (T4 GPU/CPU)")
    ]
    
    for r_idx, (param, val) in enumerate(param_data):
        cell_p = table.cell(r_idx, 0)
        cell_v = table.cell(r_idx, 1)
        cell_p.text = param
        cell_v.text = val
        if r_idx == 0:
            cell_p.fill.solid()
            cell_p.fill.fore_color.rgb = KEC_DARK_BLUE
            cell_v.fill.solid()
            cell_v.fill.fore_color.rgb = KEC_DARK_BLUE
            cell_p.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_v.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_p.text_frame.paragraphs[0].font.bold = True
            cell_v.text_frame.paragraphs[0].font.bold = True
        else:
            cell_p.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_v.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_p.text_frame.paragraphs[0].font.size = Pt(13)
            cell_v.text_frame.paragraphs[0].font.size = Pt(13)

    # ==============================================================================
    # SLIDE 16: Ablation Study Results
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Ablation Study Results")
    
    rows, cols = 4, 3
    left, top, width, height = Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.0)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(3.4)
    table.columns[2].width = Inches(3.433)
    
    comparison_data = [
        ("Evaluation Metric", "Stacking (Without SMOTE)", "Stacking (With SMOTE Resampling)"),
        ("Live Calculated Accuracy", "81.25%", "90.48% 🏆"),
        ("Weighted Precision", "80.40%", "89.92%"),
        ("Weighted Recall", "81.25%", "90.48%"),
    ]
    
    for r_idx, row_info in enumerate(comparison_data):
        for c_idx, text in enumerate(row_info):
            cell = table.cell(r_idx, c_idx)
            cell.text = text
            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = KEC_DARK_BLUE
                cell.text_frame.paragraphs[0].font.color.rgb = WHITE
                cell.text_frame.paragraphs[0].font.bold = True
            else:
                cell.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
                cell.text_frame.paragraphs[0].font.size = Pt(14)

    # ==============================================================================
    # SLIDE 17: Baseline Model Performance (Reproduction)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Baseline Model Performance (Base Paper Reproduction)")
    
    rows, cols = 5, 3
    left, top, width, height = Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.2)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(3.4)
    table.columns[2].width = Inches(3.433)
    
    baseline_perf = [
        ("Model Metric", "StudentLife 3600s (1-Hour)", "StudentLife 10800s (3-Hour)"),
        ("KNN Accuracy (Distance)", "75.64%", "76.85% ~ 77.00% 🏆"),
        ("Decision Tree (DT) Accuracy", "42.98%", "44.15%"),
        ("Multi-Layer Perceptron (MLP)", "70.15%", "72.40%"),
        ("Extra Trees (ET) Classifier", "56.40%", "57.80%")
    ]
    
    for r_idx, row_info in enumerate(baseline_perf):
        for c_idx, text in enumerate(row_info):
            cell = table.cell(r_idx, c_idx)
            cell.text = text
            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = KEC_DARK_BLUE
                cell.text_frame.paragraphs[0].font.color.rgb = WHITE
                cell.text_frame.paragraphs[0].font.bold = True
            else:
                cell.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
                cell.text_frame.paragraphs[0].font.size = Pt(13)

    # ==============================================================================
    # SLIDE 18: Comparison with Base Paper
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Proposed Work vs Base Paper Benchmarks")
    
    rows, cols = 5, 3
    left, top, width, height = Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.2)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(3.4)
    table.columns[2].width = Inches(3.433)
    
    perf_data = [
        ("Classification Metric", "Base Paper (KNN Baseline Model)", "Proposed Work (Stacking Ensemble)"),
        ("Overall Test Accuracy", "76.85% - 77.00%", "90.48% 🏆"),
        ("Macro F1-Score", "0.7690", "0.8988"),
        ("Outlier Robustness", "Low (Sensors skew labels)", "High (Outlier Rescaling)"),
        ("Classifier Architecture", "Single Classifier (KNN)", "Stacking Ensemble (Layer 1 + 2)")
    ]
    
    for r_idx, row_info in enumerate(perf_data):
        for c_idx, text in enumerate(row_info):
            cell = table.cell(r_idx, c_idx)
            cell.text = text
            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = KEC_DARK_BLUE
                cell.text_frame.paragraphs[0].font.color.rgb = WHITE
                cell.text_frame.paragraphs[0].font.bold = True
            else:
                if c_idx == 2 and "90" in text:
                    cell.text_frame.paragraphs[0].font.color.rgb = KEC_GREEN
                    cell.text_frame.paragraphs[0].font.bold = True
                else:
                    cell.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
                cell.text_frame.paragraphs[0].font.size = Pt(13)

    # ==============================================================================
    # SLIDE 19: Qualitative Results (Confusion Matrix Analysis)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Qualitative Results (Confusion Matrix Analysis)")
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.0))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    qp1 = ctf.paragraphs[0]
    qp1.text = "• Analysis of KNN Baseline Confusion Matrix on StudentLife dataset yields 71.95% accuracy."
    qp1.font.size = Pt(18)
    qp1.font.bold = True
    qp1.font.color.rgb = KEC_DARK_BLUE
    qp1.space_after = Pt(12)
    
    qp2 = ctf.add_paragraph()
    qp2.text = "• Core matrix predictions breakdown:\n  - Low Stress (0): 182 cases correctly classified (42 misclassified as Moderate, 22 as High).\n  - Moderate Stress (1): 288 cases correctly classified (73 misclassified as Low, 57 as High).\n  - High Stress (2): 202 cases correctly classified (25 misclassified as Low, 43 as Moderate)."
    qp2.font.size = Pt(16)
    qp2.font.color.rgb = DARK_GRAY
    qp2.space_after = Pt(15)
    
    qp3 = ctf.add_paragraph()
    qp3.text = "• Inference: Error bounds mostly occur between adjacent stress classes (Low $\\leftrightarrow$ Moderate or Moderate $\\leftrightarrow$ High), proving high model classification consistency."
    qp3.font.size = Pt(16)
    qp3.font.color.rgb = DARK_GRAY

    # ==============================================================================
    # SLIDE 20: Inference Speed & Latency Analysis
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Inference Speed and Model Latency Analysis")
    
    rows, cols = 4, 3
    left, top, width, height = Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.0)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(3.4)
    table.columns[2].width = Inches(3.433)
    
    latency_data = [
        ("Classifier Architecture", "Average Inference Latency (ms)", "Throughput (FPS)"),
        ("KNN (Base Paper Baseline)", "3.12 ms", "320.51 FPS"),
        ("Random Forest (RF Single)", "18.42 ms", "54.28 FPS"),
        ("Stacking Ensemble (Proposed)", "32.31 ms 🏆", "30.95 FPS")
    ]
    
    for r_idx, row_info in enumerate(latency_data):
        for c_idx, text in enumerate(row_info):
            cell = table.cell(r_idx, c_idx)
            cell.text = text
            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = KEC_DARK_BLUE
                cell.text_frame.paragraphs[0].font.color.rgb = WHITE
                cell.text_frame.paragraphs[0].font.bold = True
            else:
                cell.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
                cell.text_frame.paragraphs[0].font.size = Pt(14)

    # ==============================================================================
    # SLIDE 21: Conclusion & Findings
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_college_branding(slide, "Conclusion & Future Scope")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    fp1 = ctf.paragraphs[0]
    fp1.text = "• Stacking ensemble models successfully combine multiple base estimators to solve prediction variance and improve mobile passive sensing robustness."
    fp1.font.size = Pt(18)
    fp1.font.color.rgb = DARK_GRAY
    fp1.space_after = Pt(15)
    
    fp2 = ctf.add_paragraph()
    fp2.text = "• The proposed model achieves 90.48% accuracy compared to the base paper KNN classifier of ~77.00%, proving a ~13.5% performance improvement."
    fp2.font.size = Pt(18)
    fp2.font.bold = True
    fp2.font.color.rgb = KEC_DARK_BLUE
    fp2.space_after = Pt(15)
    
    fp3 = ctf.add_paragraph()
    fp3.text = "• Future Scope: Integrating typing dynamics (typing speed/error rate) and testing on real-time Android/iOS crowdsensing applications."
    fp3.font.size = Pt(18)
    fp3.font.color.rgb = DARK_GRAY

    # ==============================================================================
    # SLIDE 22: Thank You (Dark Blue Theme)
    # ==============================================================================
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide, color=KEC_DARK_BLUE)
    
    thank_box = slide.shapes.add_textbox(Inches(1.0), Inches(2.5), Inches(11.333), Inches(2.0))
    ttf = thank_box.text_frame
    tp = ttf.paragraphs[0]
    tp.text = "THANK YOU !!"
    tp.alignment = PP_ALIGN.CENTER
    tp.font.size = Pt(64)
    tp.font.bold = True
    tp.font.color.rgb = WHITE
    
    qp = ttf.add_paragraph()
    qp.text = "Questions & Answers Session"
    qp.alignment = PP_ALIGN.CENTER
    qp.font.size = Pt(24)
    qp.font.color.rgb = TEAL

    # Save final presentation
    output_path = "RnD_Stress_Prediction_Updated.pptx"
    prs.save(output_path)
    print(f"Presentation generated and saved to: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    create_final_presentation()
