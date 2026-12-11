import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        
        if self._pageNumber > 1:
            self.drawString(54, 755, "Bullet-by-Bullet Viva Delivery Guide | Varshasri K (23ISR060)")
            self.drawRightString(612 - 54, 755, "Kongu Engineering College")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 750, 612 - 54, 750)

        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 45, 612 - 54, 45)
        self.drawString(54, 32, "Point-by-Point Spoken Presentation Script - Project Work - I")
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(612 - 54, 32, page_text)
        self.restoreState()

def build_pdf():
    pdf_filename = r"c:\Users\DELL\OneDrive\Desktop\R and D\Bullet_by_Bullet_Presentation_Guide.pdf"
    
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    primary_color = colors.HexColor("#1E3A8A")     # Navy
    secondary_color = colors.HexColor("#0D9488")   # Teal
    dark_neutral = colors.HexColor("#1F2937")      # Slate 800
    light_bg = colors.HexColor("#F8FAFC")          # Slate 50
    border_color = colors.HexColor("#CBD5E1")      # Slate 300
    bullet_header_bg = colors.HexColor("#EFF6FF")  # Blue 50
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=primary_color,
        spaceAfter=4,
        alignment=1
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=secondary_color,
        spaceAfter=10,
        alignment=1
    )
    
    meta_style = ParagraphStyle(
        'DocMeta',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#4B5563"),
        alignment=1
    )
    
    h1_style = ParagraphStyle(
        'SlideTitleHeader',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=primary_color,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )
    
    point_title = ParagraphStyle(
        'PointTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#1E40AF")
    )
    
    point_speech = ParagraphStyle(
        'PointSpeech',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=12.5,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=2
    )

    story = []
    
    story.append(Paragraph("SMARTPHONE-BASED STRESS PREDICTION IN ADULTS USING STACKING ENSEMBLES AND EXPLAINABLE AI", title_style))
    story.append(Paragraph("POINT-BY-POINT SPOKEN PRESENTATION GUIDE (SLIDES 2 TO 19)", subtitle_style))
    story.append(Paragraph("<b>Candidate:</b> Varshasri K (Roll No: 23ISR060) &nbsp;|&nbsp; <b>Degree:</b> M.Sc (Software Systems)<br/>"
                           "<b>Supervisor:</b> Dr. C. Jamunadevi, Assistant Professor (SLG), Dept. of Computer Technology - PG<br/>"
                           "<b>Kongu Engineering College, Perundurai</b> &nbsp;|&nbsp; <b>Project Work - I (22ISP71)</b>", meta_style))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary_color, spaceBefore=2, spaceAfter=8))
    
    slides_data = [
        (
            "Slide 2: Problem Statement",
            "Opening line: 'Moving on to the Problem Statement of our research...'",
            [
                (
                    "Point 1 on Screen: 'Stress is a growing mental health concern...'",
                    "First — The Growing Health Crisis:",
                    "Stress is a silent epidemic that severely impacts daily productivity and leads to chronic cardiovascular and neurological complications, making continuous early detection crucial."
                ),
                (
                    "Point 2 on Screen: 'Existing methods depend on highly intrusive and expensive wearables...'",
                    "Second — The Wearable Device Bottleneck:",
                    "Existing detection methods rely on intrusive chest straps or wristbands. Users suffer from 'wearable adherence fatigue'—they find it uncomfortable and impractical for 24/7 continuous wear."
                ),
                (
                    "Point 3 on Screen: 'Smartphone passive sensing offers a non-intrusive alternative but historically lower accuracy (~77%)...'",
                    "Third — The Accuracy and Explainability Gap:",
                    "Smartphones provide an unobtrusive alternative, but historically they only achieved around 77% accuracy and acted as uninterpretable black boxes. Our project directly bridges this accuracy and transparency gap."
                )
            ]
        ),
        (
            "Slide 3: Introduction",
            "Opening line: 'In our Introduction, we leverage passive digital phenotyping...'",
            [
                (
                    "Point 1 on Screen: 'Smartphone passive sensing leverages behavioral, environmental indicators...'",
                    "The Digital Phenotyping Concept:",
                    "Smartphones act as an omnipresent digital proxy, continuously capturing real-world behavioral and environmental patterns without requiring dedicated hardware."
                ),
                (
                    "Point 2 on Screen: '5 Continuous Dimensions (Screen, Social, Physical, Mobility, Environmental)...'",
                    "The 5 Telemetry Modalities:",
                    "We monitor Screen time and app dwell times, Social communication logs, Physical activity from accelerometers, Spatial mobility through GPS variance, and Environmental context like ambient noise and Wi-Fi stability."
                ),
                (
                    "Point 3 on Screen: 'The proposed work applies optimized ML (XGBoost, LightGBM, CatBoost) & XAI...'",
                    "Our Proposed Solution:",
                    "We apply optimized gradient-boosted trees and Explainable AI (SHAP and LIME) on the StudentLife dataset to predict stress reliably without wearable devices."
                )
            ]
        ),
        (
            "Slide 4: Objectives",
            "Opening line: 'The five primary research objectives of our project are...'",
            [
                (
                    "Point 1 on Screen: 'Analyze the trade-off between device intrusiveness and performance...'",
                    "Objective 1 — Intrusiveness Trade-off Analysis:",
                    "To examine whether comfortable smartphone sensing can match the accuracy of restrictive biometric hardware."
                ),
                (
                    "Point 2 on Screen: 'Replicate the base research paper's models...'",
                    "Objective 2 — Baseline Replication:",
                    "To reproduce and evaluate the published baseline models on smartphone and wearable datasets."
                ),
                (
                    "Point 3 on Screen: 'Implement optimized ML models & Stacking Ensemble...'",
                    "Objective 3 — Ensemble Architecture Development:",
                    "To train optimized tree estimators—XGBoost, LightGBM, and CatBoost—and combine them into a high-performance Stacking Ensemble."
                ),
                (
                    "Point 4 on Screen: 'Integrate Explainable AI (SHAP and LIME)...'",
                    "Objective 4 — Explainability Integration:",
                    "To provide global and local model transparency so clinicians and users understand why a prediction was made."
                ),
                (
                    "Point 5 on Screen: 'Design a lightweight, real-time framework...'",
                    "Objective 5 — Mobile Edge Deployment:",
                    "To establish a lightweight inference engine suitable for on-device mobile execution."
                )
            ]
        ),
        (
            "Slide 5: Literature Survey (Base Paper)",
            "Opening line: 'Our primary reference benchmark is published in Elsevier (2026)...'",
            [
                (
                    "Point 1 on Screen: 'Base Paper: Bello-Orgaz et al., BSPC (Elsevier), 2026...'",
                    "Foundational Reference:",
                    "The study analyzed machine learning complexity versus device intrusiveness across wearables and smartphones."
                ),
                (
                    "Point 2 on Screen: 'F1-Scores: Smartphone (KNN): 77.19%, Wristband: 98.86%, Chest Strap: 100%'",
                    "The Benchmark Performance Gap:",
                    "While chest straps reached 100% and wristbands 98.86%, smartphones only achieved 77.19% F1-score with basic KNN models."
                ),
                (
                    "Point 3 on Screen: 'Aggregated features outperform time-series features...'",
                    "Core Insight for Our Work:",
                    "Their findings proved that aggregating features into structured temporal windows outperforms raw time-series data, motivating our 3-hour window design."
                )
            ]
        ),
        (
            "Slides 6, 7 & 8: Table of Surveyed Papers (1 to 16)",
            "Opening line: 'Across slides 6, 7, and 8, we synthesized 16 papers into 4 critical research gaps...'",
            [
                (
                    "Category 1 from Literature:",
                    "Gap 1 — Wearable Adherence Barrier:",
                    "Most studies rely on biometric sensors requiring continuous skin contact, leading to high user drop-out rates."
                ),
                (
                    "Category 2 from Literature:",
                    "Gap 2 — Low Accuracy of Mobile Classifiers:",
                    "Prior smartphone studies used simplistic models like single KNN or Random Forest, remaining stuck around 77% accuracy."
                ),
                (
                    "Category 3 from Literature:",
                    "Gap 3 — Unaddressed Class Imbalance:",
                    "Real-world stress data is heavily skewed toward low stress; previous works failed to balance distributions effectively."
                ),
                (
                    "Category 4 from Literature:",
                    "Gap 4 — Black-Box Opacity:",
                    "Deep learning models offered high computation without interpretable clinical explanations. Our work resolves all four gaps."
                )
            ]
        ),
        (
            "Slide 9: Dataset Description",
            "Opening line: 'Here is the empirical dataset profile utilized in our study...'",
            [
                (
                    "Point 1 on Screen: 'Dataset 1: StudentLife Dataset (Dartmouth College)...'",
                    "Benchmark Dataset Source:",
                    "We used Dartmouth College's StudentLife dataset, capturing 10 weeks of continuous student behavioral telemetry."
                ),
                (
                    "Point 2 on Screen: '3-Hour Temporal Window Matrix (~6,250 samples)...'",
                    "3-Hour Temporal Structuring:",
                    "Raw continuous logs were aggregated into consecutive 3-hour windows, capturing routine shifts across ~6,250 observation rows."
                ),
                (
                    "Point 3 on Screen: 'Key Attributes & Top 500 ANOVA Features...'",
                    "Feature Selection & Balancing:",
                    "We extracted behavioral app metrics and wireless signal stability ratios, isolated the top 500 predictors via ANOVA F-tests, and balanced classes using SMOTE."
                )
            ]
        ),
        (
            "Slide 10: Proposed Methodology",
            "Opening line: 'This table summarizes our technical pipeline across six core stages...'",
            [
                (
                    "Row 1 & 2 on Screen: 'Data Preprocessing & Feature Engineering...'",
                    "Cleaning and Engineering:",
                    "Missing values are imputed via KNN, outliers scaled using RobustScaler, and classes balanced with SMOTE while engineering behavioral and stability ratios."
                ),
                (
                    "Row 3 & 4 on Screen: 'Feature Selection & Core ML Models...'",
                    "Selection and Base Models:",
                    "ANOVA F-tests isolate 500 features and RFE distills 25 core features. We train XGBoost, LightGBM, CatBoost, and Extra Trees."
                ),
                (
                    "Row 5 & 6 on Screen: 'Ensemble Model & Explainable AI...'",
                    "Stacking and Explainability:",
                    "A Stacking Classifier with a Logistic Regression meta-learner finalizes predictions, while SHAP and LIME provide global and local transparency."
                )
            ]
        ),
        (
            "Slide 11: Modules",
            "Opening line: 'The software architecture is divided into seven sequential modules...'",
            [
                (
                    "Modules 1 to 3 on Screen: 'Ingestion, Preprocessing, Feature Engineering...'",
                    "Data Preparation Tier:",
                    "Modules 1 through 3 handle data loading, missing value imputation, outlier normalization, and behavioral feature extraction."
                ),
                (
                    "Modules 4 to 5 on Screen: 'Ensemble Training & Explainable AI...'",
                    "Intelligence Tier:",
                    "Module 4 trains base gradient-boosted trees and the stacking meta-learner, while Module 5 integrates SHAP and LIME."
                ),
                (
                    "Modules 6 to 7 on Screen: 'Evaluation & Model Deployment...'",
                    "Validation & Delivery Tier:",
                    "Module 6 validates test metrics, and Module 7 serializes the pipeline into ONNX/TFLite for lightweight mobile deployment."
                )
            ]
        ),
        (
            "Slide 12: Architecture (Figure 4.1)",
            "Opening line: 'Figure 4.1 illustrates our complete system architecture design...'",
            [
                (
                    "Top Block: 'Data Collection & Data Cleaning...'",
                    "Ingestion and Target Mapping:",
                    "Passive mobile sensor telemetry and EMA surveys flow through cleaning, where 3-class survey ratings are mapped into binary Normal/Low vs High Stress."
                ),
                (
                    "Middle Block: 'Feature Engineering & Base Models...'",
                    "Feature Extraction & Base Learners:",
                    "Behavioral and contextual stability metrics feed five base learners: SVM, LightGBM, XGBoost, Extra Trees, and CatBoost."
                ),
                (
                    "Bottom Block: 'Stacking Ensemble & Meta-Learner (Logistic Regression)...'",
                    "Meta-Learner Classification:",
                    "Out-of-fold probability vectors are passed to our Logistic Regression Meta-Learner, which optimizes the decision boundary to generate the final stress prediction."
                )
            ]
        ),
        (
            "Slide 13: Accuracy & F1-Score Metrics Across Models",
            "Opening line: 'This bar chart compares Accuracy and F1-Score across all models...'",
            [
                (
                    "First Bar: 'Stacking Ensemble (Accuracy: 0.8924, F1-Score: 0.8891)'",
                    "The Top Performer — Stacking Ensemble:",
                    "Our Stacking Ensemble achieved the highest benchmark at 89.24% accuracy and 88.91% F1-score, confirming the benefit of meta-learning."
                ),
                (
                    "Second Bar: 'CatBoost (Accuracy: 0.8863, F1-Score: 0.8812)'",
                    "Top Standalone Model — CatBoost:",
                    "CatBoost proved to be the strongest single algorithm at 88.63%, excelling on heterogeneous and categorical sensor data."
                ),
                (
                    "Remaining Bars: 'Extra Trees (0.8521), XGBoost (0.8440), LightGBM (0.8416), SVM (0.8344)'",
                    "Base Learner Clustering:",
                    "The remaining tree ensembles clustered around 84% to 85%, significantly outperforming the baseline SVM at 83.44%."
                )
            ]
        ),
        (
            "Slide 14: Stacking Ensemble Confusion Matrix",
            "Opening line: 'Here is the Confusion Matrix evaluated on 1,250 unseen test samples...'",
            [
                (
                    "Diagonal Cells: '814 True Negatives, 250 True Positives'",
                    "Strong Diagonal Concentration:",
                    "The model accurately classified 814 Normal/Low stress samples and 250 High stress samples, demonstrating high discriminative accuracy."
                ),
                (
                    "Off-Diagonal Cells: '73 False Positives, 113 False Negatives'",
                    "Low Error Distribution:",
                    "With only 73 false alarms and 113 missed instances out of 1,250 samples, this confirms that SMOTE successfully eliminated majority-class bias."
                )
            ]
        ),
        (
            "Slide 15: Recall & Precision Comparison",
            "Opening line: 'In digital healthcare, precision and recall must remain in strict equilibrium...'",
            [
                (
                    "Left Bar: 'Recall: 0.8924 (89.24%)'",
                    "High Clinical Recall:",
                    "A recall of 89.24% ensures that users undergoing acute mental stress are rarely missed by the screening system."
                ),
                (
                    "Right Bar: 'Precision: 0.8912 (89.12%)'",
                    "High Clinical Precision:",
                    "A precision of 89.12% prevents notification fatigue by ensuring that stress warnings are highly trustworthy and free from false alarms."
                )
            ]
        ),
        (
            "Slide 16: Accuracy Comparison: Base Paper vs Proposed Work",
            "Opening line: 'This chart demonstrates the central breakthrough of our project...'",
            [
                (
                    "Red Bar: 'Base Paper (BSPC Elsevier 2026): 77.19%'",
                    "The Published Baseline:",
                    "The published benchmark achieved only 77.19% accuracy using conventional classifiers on passive smartphone telemetry."
                ),
                (
                    "Green Bar: 'Proposed Work (Stacking Ensemble): 89.24%'",
                    "Our Proposed Achievement:",
                    "Our Stacking Ensemble framework elevates smartphone accuracy to 89.24%—an absolute leap of over 12%, proving smartphones can achieve wearable-grade precision."
                )
            ]
        ),
        (
            "Slide 17: Observation",
            "Opening line: 'From our experimental findings, four key observations emerge...'",
            [
                (
                    "Observation 1 & 2 on Screen:",
                    "Stacking Stability & Temporal Windowing:",
                    "Stacking ensembles consistently outperform single models, and 3-hour windowing captures contextual behavioral shifts efficiently."
                ),
                (
                    "Observation 3 & 4 on Screen:",
                    "SMOTE Balancing & SHAP Explainability:",
                    "SMOTE eliminated class skewness, while SHAP proved that continuous app usage duration and Wi-Fi stability are the primary predictors of human stress."
                )
            ]
        ),
        (
            "Slide 18: Final Result Summary Dataset",
            "Opening line: 'To conclude the evaluation of our proposed framework...'",
            [
                (
                    "Top Section: 'Dataset: StudentLife 3-Hour Matrix (~6,250 samples, 1,250 test samples)'",
                    "Empirical Validation Scope:",
                    "Validated on 6,250 temporal samples and evaluated on 1,250 hold-out test instances with Top 500 ANOVA features."
                ),
                (
                    "Middle Section: 'Model Results: Stacking Ensemble — Accuracy: 89.31%, F1-Score: 89.18%'",
                    "State-of-the-Art Results:",
                    "Our Stacking Ensemble achieved 89.31% accuracy and an 89.18% F1-score with balanced precision and recall."
                ),
                (
                    "Bottom Section: 'Key Finding: Smartphone passive sensing is a viable alternative to wearables'",
                    "Final Conclusive Takeaway:",
                    "We have proven that smartphone passive sensing combined with stacking ensembles is a viable, non-intrusive alternative to wearable bio-sensors."
                )
            ]
        ),
        (
            "Slide 19: Thank You!",
            "Opening line: 'Thank you very much for your time and kind attention...'",
            [
                (
                    "Closing Courtesy:",
                    "Open for Viva Discussion:",
                    "I am now open to your valuable observations, questions, and guidance."
                )
            ]
        )
    ]
    
    for s_title, s_intro, points in slides_data:
        box = []
        box.append(Paragraph(f"<b>{s_title}</b>", h1_style))
        box.append(Paragraph(f"<b>Transition / Opening:</b> <i>{s_intro}</i>", ParagraphStyle('Tr', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8, leading=11, textColor=secondary_color, spaceAfter=4)))
        
        for on_screen, spoken_heading, spoken_expl in points:
            p_content = []
            p_content.append(Paragraph(f"<font color='#64748B'><b>[On Screen]</b> {on_screen}</font>", ParagraphStyle('Scr', parent=styles['Normal'], fontName='Helvetica', fontSize=7.5, leading=10)))
            p_content.append(Paragraph(f"<b>Say Heading:</b> <b>{spoken_heading}</b>", point_title))
            p_content.append(Paragraph(f"<b>Spoken 1-2 Lines:</b> \"{spoken_expl}\"", point_speech))
            
            t_pt = Table([[p_content]], colWidths=[496])
            t_pt.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), light_bg),
                ('BOX', (0,0), (-1,-1), 0.5, border_color),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 4),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4)
            ]))
            box.append(t_pt)
            box.append(Spacer(1, 3))
            
        t_box = Table([[box]], colWidths=[504])
        t_box.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), bullet_header_bg),
            ('BOX', (0,0), (-1,-1), 1, primary_color),
            ('LEFTPADDING', (0,0), (-1,-1), 6),
            ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5)
        ]))
        story.append(KeepTogether(t_box))
        story.append(Spacer(1, 6))
        
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully built: {pdf_filename}")

if __name__ == '__main__':
    build_pdf()
