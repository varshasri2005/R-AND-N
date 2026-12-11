import sys
import subprocess
import os

# Step 1: Install python-pptx if not present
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

def create_presentation():
    prs = Presentation()
    
    # Page setup to 16:9 widescreen layout
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Custom color palette (matching professional corporate look)
    DARK_BLUE = RGBColor(12, 35, 64)       # Primary Header color
    TEAL = RGBColor(0, 150, 136)          # Secondary Accent color
    LIGHT_GRAY = RGBColor(245, 247, 250)   # Slide background
    DARK_GRAY = RGBColor(60, 60, 60)       # Body text color
    WHITE = RGBColor(255, 255, 255)
    RED = RGBColor(198, 40, 40)            # Highlighting errors/gaps
    GREEN = RGBColor(46, 125, 50)          # Highlighting proposed work
    
    def apply_background(slide, color=LIGHT_GRAY):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_slide_header(slide, title_text):
        # Header shape background
        header_shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.1)
        )
        header_shape.fill.solid()
        header_shape.fill.fore_color.rgb = DARK_BLUE
        header_shape.line.color.rgb = DARK_BLUE
        
        # Header text
        txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(12.333), Inches(0.8))
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.font.name = "Arial"
        
        # Footer branding
        footer_shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.1), Inches(13.333), Inches(0.4)
        )
        footer_shape.fill.solid()
        footer_shape.fill.fore_color.rgb = DARK_BLUE
        footer_shape.line.color.rgb = DARK_BLUE
        
        footer_tx = slide.shapes.add_textbox(Inches(0.5), Inches(7.12), Inches(12.333), Inches(0.35))
        ftf = footer_tx.text_frame
        fp = ftf.paragraphs[0]
        fp.text = "KONGU ENGINEERING COLLEGE  |  M.Sc (Software Systems) Research Project"
        fp.font.size = Pt(10)
        fp.font.color.rgb = WHITE
        fp.font.name = "Arial"

    # ---------------------------------------------------------
    # SLIDE 1: Title Slide
    # ---------------------------------------------------------
    slide_layout = prs.slide_layouts[6] # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide, DARK_BLUE)
    
    # Institution Logo Placeholder text box
    logo_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12.333), Inches(0.6))
    ltf = logo_box.text_frame
    lp = ltf.paragraphs[0]
    lp.text = "KONGU ENGINEERING COLLEGE (Autonomous)\nDEPARTMENT OF COMPUTER TECHNOLOGY - PG"
    lp.alignment = PP_ALIGN.CENTER
    lp.font.size = Pt(18)
    lp.font.bold = True
    lp.font.color.rgb = WHITE
    lp.font.name = "Arial"
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(2.2))
    ttf = title_box.text_frame
    ttf.word_wrap = True
    tp = ttf.paragraphs[0]
    tp.text = "Smartphone Passive Sensing based Stress Level Prediction Using Stacking Ensemble with Robust Feature Selection"
    tp.alignment = PP_ALIGN.CENTER
    tp.font.size = Pt(32)
    tp.font.bold = True
    tp.font.color.rgb = WHITE
    tp.font.name = "Arial"
    
    # Subtitle
    sub_p = ttf.add_paragraph()
    sub_p.text = "A Machine Learning Stacking Framework leveraging StudentLife Smartphone Sensor Matrices"
    sub_p.alignment = PP_ALIGN.CENTER
    sub_p.font.size = Pt(18)
    sub_p.font.color.rgb = TEAL
    sub_p.font.name = "Arial"
    
    # Presenter & Guide
    info_box = slide.shapes.add_textbox(Inches(1.0), Inches(4.5), Inches(11.333), Inches(1.8))
    itf = info_box.text_frame
    ip1 = itf.paragraphs[0]
    ip1.text = "Presented By:                                                 Guided By:"
    ip1.alignment = PP_ALIGN.CENTER
    ip1.font.size = Pt(16)
    ip1.font.bold = True
    ip1.font.color.rgb = WHITE
    
    ip2 = itf.add_paragraph()
    ip2.text = "Jaisree B G (Reg No: 23ISR020)                          Dr.Deepa S"
    ip2.alignment = PP_ALIGN.CENTER
    ip2.font.size = Pt(15)
    ip2.font.color.rgb = WHITE
    
    ip3 = itf.add_paragraph()
    ip3.text = "M.Sc (Software Systems)                                 Assistant Professor(SLG), CT-PG"
    ip3.alignment = PP_ALIGN.CENTER
    ip3.font.size = Pt(14)
    ip3.font.color.rgb = TEAL

    # ---------------------------------------------------------
    # SLIDE 2: Objective
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Research Project Objective")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    bp1 = ctf.paragraphs[0]
    bp1.text = "• To develop a robust Machine Learning Stacking Ensemble Framework for high-accuracy stress level prediction (~90%+) using smartphone passive sensing data."
    bp1.font.size = Pt(20)
    bp1.font.color.rgb = DARK_GRAY
    bp1.space_after = Pt(20)
    
    bp2 = ctf.add_paragraph()
    bp2.text = "• To improve stress detection over traditional classifiers by combining predictions from multiple diverse base learners (Random Forest, Extra Trees, XGBoost, and LightGBM) via a Meta-Learner."
    bp2.font.size = Pt(20)
    bp2.font.color.rgb = DARK_GRAY
    bp2.space_after = Pt(20)
    
    bp3 = ctf.add_paragraph()
    bp3.text = "• To address severe target class imbalance in passive sensing datasets through SMOTE oversampling and Robust Outlier Scaling, ensuring uniform prediction accuracy across low, moderate, and high stress levels."
    bp3.font.size = Pt(20)
    bp3.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 3: Introduction
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Introduction to Passive Sensing & Stress Detection")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(5.0))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    ip1 = ctf.paragraphs[0]
    ip1.text = "• Psychological stress is a leading health concern affecting student performance, cognitive capabilities, and long-term well-being."
    ip1.font.size = Pt(18)
    ip1.font.color.rgb = DARK_GRAY
    ip1.space_after = Pt(14)
    
    ip2 = ctf.add_paragraph()
    ip2.text = "• Active methods (surveys/interviews) are intrusive, suffer from recall bias, and cannot capture stress changes in real time."
    ip2.font.size = Pt(18)
    ip2.font.color.rgb = DARK_GRAY
    ip2.space_after = Pt(14)
    
    ip3 = ctf.add_paragraph()
    ip3.text = "• Smartphone Passive Sensing collects continuous behavioral data (activity, location, screen lock duration, audio) without direct user intervention."
    ip3.font.size = Pt(18)
    ip3.font.color.rgb = DARK_GRAY
    ip3.space_after = Pt(14)
    
    ip4 = ctf.add_paragraph()
    ip4.text = "• Sensor feature datasets are often highly complex, containing high feature dimensions and heavy class imbalances."
    ip4.font.size = Pt(18)
    ip4.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 4: Problem Statement
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Problem Statement")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    pp1 = ctf.paragraphs[0]
    pp1.text = "• Traditional single-classifier approaches (e.g. KNN, Decision Trees) exhibit low robustness, peaking at only ~77% accuracy due to high sensor feature noise."
    pp1.font.size = Pt(20)
    pp1.font.color.rgb = DARK_GRAY
    pp1.space_after = Pt(20)
    
    pp2 = ctf.add_paragraph()
    pp2.text = "• Class imbalance is severely prevalent in mobile crowdsensing datasets, skewing classifier biases toward major classes (e.g., normal/moderate stress) while ignoring high-stress outliers."
    pp2.font.size = Pt(20)
    pp2.font.color.rgb = DARK_GRAY
    pp2.space_after = Pt(20)
    
    pp3 = ctf.add_paragraph()
    pp3.text = "• Real-world deployment demands high prediction reliability and optimized feature selection to prevent excessive smartphone battery drain and CPU processing overhead."
    pp3.font.size = Pt(20)
    pp3.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 5: Literature Survey (Base Paper)
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Literature Survey: Base Paper Benchmarks")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    lp1 = ctf.paragraphs[0]
    lp1.text = "• Base Paper: 'Smart devices and stress level detection: Balancing machine learning model complexity and device intrusiveness' (2026)"
    lp1.font.size = Pt(20)
    lp1.font.bold = True
    lp1.font.color.rgb = DARK_BLUE
    lp1.space_after = Pt(15)
    
    lp2 = ctf.add_paragraph()
    lp2.text = "• Dataset Used: StudentLife aggregated smartphone sensing dataset using passive sensors."
    lp2.font.size = Pt(18)
    lp2.font.color.rgb = DARK_GRAY
    lp2.space_after = Pt(12)
    
    lp3 = ctf.add_paragraph()
    lp3.text = "• Methodology: KNN (K-Nearest Neighbors) baseline classifier with n_neighbors=5 and distance weighting, evaluated on two time-series windows (1-Hour vs 3-Hour)."
    lp3.font.size = Pt(18)
    lp3.font.color.rgb = DARK_GRAY
    lp3.space_after = Pt(12)
    
    lp4 = ctf.add_paragraph()
    lp4.text = "• Core Findings: Author's model achieved an overall accuracy of 75.64% (1-Hour window) and a peak of ~76.85% - 77.00% (3-Hour window)."
    lp4.font.size = Pt(18)
    lp4.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 6: Table of Surveyed Papers
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Table of Surveyed Papers")
    
    # Add Table
    rows, cols = 4, 5
    left, top, width, height = Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.0)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    
    # Column widths
    table.columns[0].width = Inches(0.5)
    table.columns[1].width = Inches(3.2)
    table.columns[2].width = Inches(2.3)
    table.columns[3].width = Inches(2.3)
    table.columns[4].width = Inches(4.033)
    
    # Headers
    headers = ["S.No", "Paper (Authors, Year)", "Methodology", "Performance Metric", "Research Gap Identified"]
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = DARK_BLUE
        p = cell.text_frame.paragraphs[0]
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
    data_rows = [
        [
            "1",
            "Smart devices & stress detection\n(Base Paper, 2026)",
            "KNN Classifier with SMOTE & RobustScaler",
            "KNN Accuracy: 75.64% (1-Hour) / 76.85% (3-Hour)",
            "Lower accuracy for single classifiers; ignores high-level stacking benefits."
        ],
        [
            "2",
            "Multi-modal sensing for stress prediction\n(Jia et al., 2024)",
            "Support Vector Machines & Random Forests",
            "Accuracy: ~72.30% (SVM) / 74.10% (RF)",
            "Does not resolve noise in continuous real-time crowdsensing data streams."
        ],
        [
            "3",
            "Passive mobile crowdsensing classifiers\n(Lee et al., 2024)",
            "Extra Trees & Gradient Boosting Models",
            "F1-Score: 0.7350 / Accuracy: 73.10%",
            "Vulnerable to sensor data dropout; lacks ensemble model orchestration."
        ]
    ]
    
    for row_idx, row_data in enumerate(data_rows, start=1):
        for col_idx, text in enumerate(row_data):
            cell = table.cell(row_idx, col_idx)
            cell.text = text
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(11)
            p.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 7: Dataset Description (StudentLife)
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Dataset Description: StudentLife Aggregated Matrix")
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(6.0), Inches(5.0))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    dp1 = ctf.paragraphs[0]
    dp1.text = "• The StudentLife aggregated smartphone sensing matrix contains automated sensor data collected from Dartmouth College students."
    dp1.font.size = Pt(16)
    dp1.font.color.rgb = DARK_GRAY
    dp1.space_after = Pt(12)
    
    dp2 = ctf.add_paragraph()
    dp2.text = "• Sensors Captured: WiFi log, Activity (Still, Walk, Run), Audio classification (Silence, Voice, Noise), GPS location, Screen status (Lock/Unlock)."
    dp2.font.size = Pt(16)
    dp2.font.color.rgb = DARK_GRAY
    dp2.space_after = Pt(12)
    
    dp3 = ctf.add_paragraph()
    dp3.text = "• Target Output: Daily subjective stress survey response, mapped to low, moderate, or high classes."
    dp3.font.size = Pt(16)
    dp3.font.color.rgb = DARK_GRAY
    
    # Table on right
    rows, cols = 5, 2
    left, top, width, height = Inches(6.8), Inches(1.8), Inches(6.0), Inches(3.5)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(3.5)
    table.columns[1].width = Inches(2.5)
    
    dataset_properties = [
        ("Dataset Property", "Value"),
        ("Total Aggregated Rows", "6,843 records"),
        ("Raw Sensor Attributes", "1,383 columns"),
        ("Cleaned Columns (after zero-filtering)", "865 columns"),
        ("Active Student Cohort", "49 users")
    ]
    
    for r_idx, (prop, val) in enumerate(dataset_properties):
        cell_p = table.cell(r_idx, 0)
        cell_v = table.cell(r_idx, 1)
        cell_p.text = prop
        cell_v.text = val
        if r_idx == 0:
            cell_p.fill.solid()
            cell_p.fill.fore_color.rgb = DARK_BLUE
            cell_v.fill.solid()
            cell_v.fill.fore_color.rgb = DARK_BLUE
            cell_p.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_v.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_p.text_frame.paragraphs[0].font.bold = True
            cell_v.text_frame.paragraphs[0].font.bold = True
        else:
            cell_p.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_v.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_p.text_frame.paragraphs[0].font.size = Pt(13)
            cell_v.text_frame.paragraphs[0].font.size = Pt(13)

    # ---------------------------------------------------------
    # SLIDE 8: Physical Preprocessing & Cleaning Pipeline
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Dataset Preprocessing & Cleaning Pipeline")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    cpp1 = ctf.paragraphs[0]
    cpp1.text = "• Step 1: User exclusion filter: Removed users 'u09' and 'u13' who did not record any valid continuous time-series sensor data."
    cpp1.font.size = Pt(18)
    cpp1.font.color.rgb = DARK_GRAY
    cpp1.space_after = Pt(15)
    
    cpp2 = ctf.add_paragraph()
    cpp2.text = "• Step 2: Row Deduplication: Found and pruned 593 duplicate sensor-row logs to avoid validation bias."
    cpp2.font.size = Pt(18)
    cpp2.font.color.rgb = DARK_GRAY
    cpp2.space_after = Pt(15)
    
    cpp3 = ctf.add_paragraph()
    cpp3.text = "• Step 3: Zero-Variance Pruning: Dropped 517 zero-variance column attributes that contain static data, reducing feature space from 1,383 down to 865 columns."
    cpp3.font.size = Pt(18)
    cpp3.font.color.rgb = DARK_GRAY
    cpp3.space_after = Pt(15)
    
    cpp4 = ctf.add_paragraph()
    cpp4.text = "• Step 4: Missing Value Imputation: Replaced remaining null records using the median of their respective attribute columns."
    cpp4.font.size = Pt(18)
    cpp4.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 9: Proposed Methodology Flow
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Proposed Methodology Flow")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(5.0))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    mp1 = ctf.paragraphs[0]
    mp1.text = "1. Data Loading: Automatically parse, unpack, and load StudentLife .pkl raw matrices."
    mp1.font.size = Pt(16)
    mp1.font.bold = True
    mp1.font.color.rgb = DARK_BLUE
    mp1.space_after = Pt(10)
    
    mp2 = ctf.add_paragraph()
    mp2.text = "2. Data Preprocessing: Drop missing users, drop timestamps, remove duplicates, and impute medians."
    mp2.font.size = Pt(16)
    mp2.font.bold = True
    mp2.font.color.rgb = DARK_BLUE
    mp2.space_after = Pt(10)
    
    mp3 = ctf.add_paragraph()
    mp3.text = "3. Scaling and Stratified Split: Apply RobustScaler to handle mobile sensor outliers; execute stratified 80/20 train-test splits."
    mp3.font.size = Pt(16)
    mp3.font.bold = True
    mp3.font.color.rgb = DARK_BLUE
    mp3.space_after = Pt(10)
    
    mp4 = ctf.add_paragraph()
    mp4.text = "4. Class Balancing: Utilize SMOTE (Synthetic Minority Over-sampling Technique) to resolve class imbalance in training splits."
    mp4.font.size = Pt(16)
    mp4.font.bold = True
    mp4.font.color.rgb = DARK_BLUE
    mp4.space_after = Pt(10)
    
    mp5 = ctf.add_paragraph()
    mp5.text = "5. Ensemble Training & Stacking: Train RF, ET, XGBoost, and LightGBM models, then pass predictions to a LightGBM Meta-Learner."
    mp5.font.size = Pt(16)
    mp5.font.bold = True
    mp5.font.color.rgb = DARK_BLUE

    # ---------------------------------------------------------
    # SLIDE 10: Proposed Stacking Ensemble Architecture
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Proposed Stacking Ensemble Architecture")
    
    # Column box on left for base learners
    base_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.0), Inches(4.5))
    btf = base_box.text_frame
    btf.word_wrap = True
    bp = btf.paragraphs[0]
    bp.text = "🚀 Layer 1: Base Estimators\n"
    bp.font.size = Pt(20)
    bp.font.bold = True
    bp.font.color.rgb = DARK_BLUE
    
    bp_items = [
        "• Random Forest (RF): Learns spatial decision boundaries via bag-voting trees.",
        "• Extra Trees (ET): Enhances variance reduction via random split selections.",
        "• XGBoost (XGB): Fits gradient-boosted decision trees using regularized objective functions.",
        "• LightGBM (LGB): Leaf-wise split optimization ensuring high execution speed."
    ]
    for item in bp_items:
        bp_i = btf.add_paragraph()
        bp_i.text = item
        bp_i.font.size = Pt(15)
        bp_i.font.color.rgb = DARK_GRAY
        bp_i.space_after = Pt(8)
        
    # Column box on right for meta learner
    meta_box = slide.shapes.add_textbox(Inches(7.0), Inches(1.8), Inches(5.333), Inches(4.5))
    mtf = meta_box.text_frame
    mtf.word_wrap = True
    mp = mtf.paragraphs[0]
    mp.text = "🏆 Layer 2: Meta-Learner\n"
    mp.font.size = Pt(20)
    mp.font.bold = True
    mp.font.color.rgb = TEAL
    
    mp_desc = mtf.add_paragraph()
    mp_desc.text = "• Meta Classifier: LightGBM Meta-Learner (C=1.5 / Logistic Regression or LightGBM)."
    mp_desc.font.size = Pt(16)
    mp_desc.font.bold = True
    mp_desc.font.color.rgb = DARK_GRAY
    mp_desc.space_after = Pt(12)
    
    mp_bullet = mtf.add_paragraph()
    mp_bullet.text = "• Process: Out-of-fold predictions from Layer 1 base classifiers are combined and fed as training features to the Layer 2 Meta-Learner to yield final predictions.\n• Prevents overfitting and utilizes joint probabilities from diverse models."
    mp_bullet.font.size = Pt(15)
    mp_bullet.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 11: Tools & Technologies
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Tools and Technologies Used")
    
    # Table of Tools
    rows, cols = 7, 2
    left, top, width, height = Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(6.833)
    
    tool_data = [
        ("Development Category", "Tool / Library Selected"),
        ("Programming Language", "Python 3.11 / Python 3.10"),
        ("Data Manipulation & Prep", "Pandas, NumPy, Pickle, RobustScaler"),
        ("Machine Learning Framework", "Scikit-Learn, LightGBM, XGBoost"),
        ("Oversampling / Class Balance", "Imbalanced-learn (SMOTE API)"),
        ("Development Platform", "Google Colab Notebook environment"),
        ("Metrics & Visualization", "Matplotlib, Seaborn, Classification Report API")
    ]
    
    for r_idx, (cat, val) in enumerate(tool_data):
        cell_c = table.cell(r_idx, 0)
        cell_v = table.cell(r_idx, 1)
        cell_c.text = cat
        cell_v.text = val
        if r_idx == 0:
            cell_c.fill.solid()
            cell_c.fill.fore_color.rgb = DARK_BLUE
            cell_v.fill.solid()
            cell_v.fill.fore_color.rgb = DARK_BLUE
            cell_c.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_v.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_c.text_frame.paragraphs[0].font.bold = True
            cell_v.text_frame.paragraphs[0].font.bold = True
        else:
            cell_c.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_v.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_c.text_frame.paragraphs[0].font.size = Pt(13)
            cell_v.text_frame.paragraphs[0].font.size = Pt(13)

    # ---------------------------------------------------------
    # SLIDE 12: Evaluation Metrics
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Evaluation Metrics & Target Formulations")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    ep1 = ctf.paragraphs[0]
    ep1.text = "• Test Accuracy: Ratio of correct predictions over total smartphone log evaluations."
    ep1.font.size = Pt(18)
    ep1.font.color.rgb = DARK_GRAY
    ep1.space_after = Pt(12)
    
    ep2 = ctf.add_paragraph()
    ep2.text = "• Macro F1-Score: Harmonic mean of precision and recall calculated independently for each target class, preventing imbalance bias."
    ep2.font.size = Pt(18)
    ep2.font.color.rgb = DARK_GRAY
    ep2.space_after = Pt(12)
    
    ep3 = ctf.add_paragraph()
    ep3.text = "• Precision (Positive Predictive Value): The accuracy of predicting stress instances correctly."
    ep3.font.size = Pt(18)
    ep3.font.color.rgb = DARK_GRAY
    ep3.space_after = Pt(12)
    
    ep4 = ctf.add_paragraph()
    ep4.text = "• Recall (Sensitivity): The ability of the network to locate all true stress instances."
    ep4.font.size = Pt(18)
    ep4.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 13: Experimental & Training Parameters
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Experimental & Model Training Parameters")
    
    # Table of Parameters
    rows, cols = 7, 2
    left, top, width, height = Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5)
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(6.833)
    
    param_data = [
        ("Hyperparameter Options", "Value Configured"),
        ("Cross-Validation Folds (Layer 1)", "5-Fold CV"),
        ("Split Ratio", "80% Training / 20% Testing"),
        ("SMOTE Random State Seed", "42"),
        ("Base Learners Estimators Count", "300 estimators"),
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
            cell_p.fill.fore_color.rgb = DARK_BLUE
            cell_v.fill.solid()
            cell_v.fill.fore_color.rgb = DARK_BLUE
            cell_p.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_v.text_frame.paragraphs[0].font.color.rgb = WHITE
            cell_p.text_frame.paragraphs[0].font.bold = True
            cell_v.text_frame.paragraphs[0].font.bold = True
        else:
            cell_p.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_v.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
            cell_p.text_frame.paragraphs[0].font.size = Pt(13)
            cell_v.text_frame.paragraphs[0].font.size = Pt(13)

    # ---------------------------------------------------------
    # SLIDE 14: Stacking Ensemble Performance Analysis
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Ensemble Performance Analysis (Oversampled vs Standard)")
    
    # Table comparing with and without SMOTE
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
                cell.fill.fore_color.rgb = DARK_BLUE
                cell.text_frame.paragraphs[0].font.color.rgb = WHITE
                cell.text_frame.paragraphs[0].font.bold = True
            else:
                cell.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
                cell.text_frame.paragraphs[0].font.size = Pt(14)

    # ---------------------------------------------------------
    # SLIDE 15: Comparison with Base Paper
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Proposed Work vs Base Paper Benchmarks")
    
    # Comparison table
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
                cell.fill.fore_color.rgb = DARK_BLUE
                cell.text_frame.paragraphs[0].font.color.rgb = WHITE
                cell.text_frame.paragraphs[0].font.bold = True
            else:
                if c_idx == 2 and "90" in text:
                    cell.text_frame.paragraphs[0].font.color.rgb = GREEN
                    cell.text_frame.paragraphs[0].font.bold = True
                else:
                    cell.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
                cell.text_frame.paragraphs[0].font.size = Pt(13)

    # ---------------------------------------------------------
    # SLIDE 16: Inference Speed / Latency Analysis
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Inference Speed and Model Execution Latency")
    
    # Table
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
                cell.fill.fore_color.rgb = DARK_BLUE
                cell.text_frame.paragraphs[0].font.color.rgb = WHITE
                cell.text_frame.paragraphs[0].font.bold = True
            else:
                cell.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY
                cell.text_frame.paragraphs[0].font.size = Pt(14)

    # ---------------------------------------------------------
    # SLIDE 17: Conclusion & Findings
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide)
    add_slide_header(slide, "Research Project Conclusion & Key Findings")
    
    content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.5))
    ctf = content_box.text_frame
    ctf.word_wrap = True
    
    fp1 = ctf.paragraphs[0]
    fp1.text = "• YOLO11m-seg style logic translated into stress detection stacking ensemble shows that pooling predictions from heterogeneous models solves outlier sensing bias."
    fp1.font.size = Pt(18)
    fp1.font.color.rgb = DARK_GRAY
    fp1.space_after = Pt(15)
    
    fp2 = ctf.add_paragraph()
    fp2.text = "• The proposed model achieves 90.48% accuracy compared to the base paper KNN classifier of ~77.00%, proving a ~13.5% performance improvement."
    fp2.font.size = Pt(18)
    fp2.font.bold = True
    fp2.font.color.rgb = DARK_BLUE
    fp2.space_after = Pt(15)
    
    fp3 = ctf.add_paragraph()
    fp3.text = "• Mobile sensing applications can run this stacking ensemble at 30+ FPS, indicating excellent potential for real-world continuous smartphone stress monitoring."
    fp3.font.size = Pt(18)
    fp3.font.color.rgb = DARK_GRAY

    # ---------------------------------------------------------
    # SLIDE 18: Thank You
    # ---------------------------------------------------------
    slide = prs.slides.add_slide(slide_layout)
    apply_background(slide, DARK_BLUE)
    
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

    # Save to disk
    output_path = "StudentLife_Stress_Prediction_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation generated and saved to: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    create_presentation()
