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
        
        # Header (Pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 755, "Complete Viva Spoken Presentation (Slide 1 to 19) | Varshasri K (23ISR060)")
            self.drawRightString(612 - 54, 755, "Kongu Engineering College")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 750, 612 - 54, 750)

        # Footer (All pages)
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 45, 612 - 54, 45)
        self.drawString(54, 32, "Confidential - Project Work - I (22ISP71) Final Presentation Script")
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(612 - 54, 32, page_text)
        self.restoreState()

def build_pdf():
    pdf_filename = r"c:\Users\DELL\OneDrive\Desktop\R and D\Complete_Slide_by_Slide_Speech_and_Explanation.pdf"
    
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
    callout_bg = colors.HexColor("#F0FDF4")        # Green 50
    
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
    
    h2_style = ParagraphStyle(
        'SectionHeading2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13.5,
        textColor=primary_color,
        spaceBefore=2,
        spaceAfter=2,
        keepWithNext=True
    )
    
    speech_style = ParagraphStyle(
        'SpeechScript',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=12.5,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=3
    )

    story = []
    
    story.append(Paragraph("SMARTPHONE-BASED STRESS PREDICTION IN ADULTS USING STACKING ENSEMBLES AND EXPLAINABLE AI", title_style))
    story.append(Paragraph("COMPLETE SLIDE-BY-SLIDE VIVA VOCE SPOKEN PRESENTATION SCRIPT (SLIDES 1 TO 19)", subtitle_style))
    story.append(Paragraph("<b>Candidate:</b> Varshasri K (Roll No: 23ISR060) &nbsp;|&nbsp; <b>Degree:</b> M.Sc (Software Systems)<br/>"
                           "<b>Supervisor:</b> Dr. C. Jamunadevi, Assistant Professor (SLG), Dept. of Computer Technology - PG<br/>"
                           "<b>Kongu Engineering College, Perundurai</b> &nbsp;|&nbsp; <b>Project Work - I (22ISP71)</b>", meta_style))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary_color, spaceBefore=2, spaceAfter=8))
    
    slides_content = [
        (
            "Slide 1: Title Slide",
            "Opening & Formal Greeting",
            "20s",
            "A very pleasant morning/afternoon to the respected external examiner, internal dignitaries, industry experts, and my project guide Dr. C. Jamunadevi. I am Varshasri K, from M.Sc Software Systems. Today, I am presenting my Project Work - I titled 'Smartphone-Based Stress Prediction in Adults Using Stacking Ensembles and Explainable AI'.",
            "Stand upright with a warm smile, maintain tri-directional eye contact across all panel members. Speak with steady volume.",
            "Formally introduces candidate, roll number, project title, guide, and department."
        ),
        (
            "Slide 2: Problem Statement",
            "Clinical Motivation & Existing Bottlenecks",
            "35s",
            "Stress is a severe mental health crisis that directly impacts daily productivity and leads to chronic cardiovascular and neurological disorders. Currently, continuous stress detection relies heavily on intrusive and expensive wearable devices—such as chest straps and smart wristbands—which cause wearable adherence fatigue for 24/7 continuous wear. While smartphone passive sensing offers a completely non-intrusive alternative, prior literature exhibits low prediction accuracy around 77% and lacks algorithmic interpretability. This is the critical problem our project solves.",
            "Emphasize two core phrases: 'Wearable Adherence Fatigue' and 'Low Smartphone Accuracy (~77%)'.",
            "Highlights that while wearables achieve high accuracy, user discomfort prevents daily adoption; smartphones solve this but need higher accuracy."
        ),
        (
            "Slide 3: Introduction",
            "Digital Phenotyping via Smartphone Telemetry",
            "35s",
            "Smartphones serve as a continuous digital proxy for human behavior, capturing what is known as digital phenotyping. Our system collects passive sensor data across five core dimensions: Screen activity including daily screen time and unlock counts; Social communication logs; Physical movement through accelerometer telemetry; Spatial-temporal mobility via location variance; and Environmental context including ambient noise and Wi-Fi stability. By applying optimized gradient-boosted trees and Explainable AI, we predict stress levels accurately without any physical wearables.",
            "Point to the 5 passive sensing dimensions on screen. Stress that NO external device or sensor is required.",
            "Defines digital phenotyping across screen, communication, movement, mobility, and ambient environmental stability."
        ),
        (
            "Slide 4: Objectives",
            "Research Objectives & Scope",
            "30s",
            "Our primary objectives are: First, to analyze the trade-off between device intrusiveness and stress prediction performance. Second, to reproduce the base research paper's benchmark models. Third, to design and train an optimized Stacking Ensemble combining gradient-boosted trees. Fourth, to integrate Explainable AI using SHAP and LIME for transparent decision boundaries. And fifth, to design a lightweight framework suitable for mobile edge deployment.",
            "Deliver briskly as distinct bullet points. Demonstrates a well-structured research scope.",
            "Sets out the 5 core milestones covering trade-off analysis, baseline replication, ensemble training, XAI, and mobile deployment."
        ),
        (
            "Slide 5: Literature Survey (Base Paper)",
            "Foundational Reference Benchmark",
            "35s",
            "Our baseline research paper is published in Elsevier's Biomedical Signal Processing and Control (2026) by Bello-Orgaz et al. Their benchmark revealed a major performance gap: invasive chest straps achieved 100% and wristbands achieved 98.86%, but smartphones only achieved an F1-score of 77.19% using basic KNN models. Aggregated features were proven to outperform raw time-series data. Our research goal was to close this 23% gap and elevate smartphone accuracy to match wearable standards.",
            "Clearly mention Elsevier (2026) and the baseline smartphone score of 77.19%.",
            "Establishes the published reference point that your project directly challenges and surpasses."
        ),
        (
            "Slides 6, 7 & 8: Table of Surveyed Papers (1 to 16)",
            "Systematic Literature Review of 16 Landmark Papers",
            "45s Total",
            "Across slides 6, 7, and 8, we conducted an exhaustive review of 16 peer-reviewed papers published between 2025 and 2026 across IEEE, ACM, Springer, and Nature. From this literature, we synthesized four critical research gaps: 1. Excessive dependence on intrusive biometric hardware with low user adherence; 2. Sub-80% smartphone accuracy due to basic, unoptimized classifiers; 3. Lack of handling for severe class imbalance in psychological datasets; and 4. Algorithmic opacity in black-box deep neural networks. Our proposed framework directly addresses every one of these identified gaps.",
            "Do NOT read paper-by-paper! Group all 16 papers into the 4 research gaps. This impresses the external examiner immensely.",
            "Synthesizes 16 recent papers into four actionable research gaps that your proposed methodology solves."
        ),
        (
            "Slide 9: Dataset Description",
            "StudentLife Dataset & 3-Hour Temporal Matrix",
            "35s",
            "We utilized the benchmark StudentLife Dataset from Dartmouth College, which monitored students continuously over a 10-week academic term. Raw sensing logs were structured into consecutive 3-hour temporal windows, yielding approximately 6,250 analytical matrix samples. Key attributes include total app usage time, active multitasking counts, and network stability. To resolve real-world class imbalance, we balanced the training partition using SMOTE, and selected the top 500 predictive features via ANOVA F-tests.",
            "Mention Dartmouth College, 3-hour consecutive temporal windows, ~6,250 samples, and SMOTE balancing.",
            "Validates dataset source, temporal feature restructuring, statistical feature selection, and class balancing."
        ),
        (
            "Slide 10: Proposed Methodology",
            "Component Pipeline Specifications",
            "35s",
            "This table outlines our technical methodology pipeline: In data preprocessing, missing values are resolved via KNN imputation, sensor outliers normalized via RobustScaler, and classes balanced using SMOTE. Feature engineering extracts app dwell times, typing dynamics, and wireless stability ratios. For modeling, we trained four optimized tree estimators: CatBoost, LightGBM, XGBoost, and Extra Trees, combined via a Stacking Classifier with a Logistic Regression meta-learner. Finally, SHAP and LIME provide global and local explainability.",
            "Walk through: Preprocessing -> Feature Selection -> Base Models -> Meta-Learner -> XAI.",
            "Presents the full engineering pipeline from cleaning and outlier scaling to gradient boosting ensembles and XAI."
        ),
        (
            "Slide 11: Modules",
            "The 7 Core Engineering Modules",
            "20s",
            "The framework is divided into seven structured engineering modules: 1. Data Ingestion & Integration, 2. Data Preprocessing & Cleaning, 3. Feature Engineering & Selection, 4. Machine Learning & Ensemble Training, 5. Explainable AI, 6. Performance Evaluation & Visualization, and 7. Model Deployment & Monitoring.",
            "Keep it under 20 seconds. Shows clean software architecture and methodical design.",
            "Demonstrates structured, modular software architecture following academic software engineering standards."
        ),
        (
            "Slide 12: Architecture",
            "Figure 4.1 System Architecture Flowchart",
            "40s",
            "Figure 4.1 illustrates our complete system architecture design. Multi-modal passive sensor logs and EMA survey labels are ingested and cleaned. The engineered behavioral and contextual metrics are passed to five diverse base estimators: SVM, LightGBM, XGBoost, Extra Trees, and CatBoost. The out-of-fold probability vectors generated by these diverse learners are subsequently routed to our Logistic Regression Meta-Learner, which optimizes the decision boundary to produce the final, calibrated stress prediction.",
            "Trace the flowchart on screen: Data Collection -> Cleaning -> Base Models -> Stacking Ensemble -> Meta-Learner -> Stress Classification.",
            "Visual walkthrough of the complete end-to-end data pipeline from multi-modal sensor inputs to ensemble classification."
        ),
        (
            "Slide 13: Accuracy & F1-Score Metrics Across Models",
            "Ensemble & Standalone Model Benchmark Chart",
            "35s",
            "Slide 13 demonstrates the benchmark comparison across all models on the 3-hour dataset. Our Stacking Ensemble achieved the highest performance with 89.24% Accuracy and an 88.91% F1-Score. Among standalone classifiers, CatBoost performed best at 88.63% due to its superior handling of categorical and heterogeneous sensor logs. By stacking these diverse architectures, the meta-learner corrects individual model variances, outperforming every single standalone classifier.",
            "Point to Stacking Ensemble as #1 (89.24%), CatBoost as #2 (88.63%), beating SVM (83.44%).",
            "Empirical verification proving the superiority of the Stacking Ensemble over all standalone base learners."
        ),
        (
            "Slide 14: Stacking Ensemble Confusion Matrix",
            "Evaluation on 1,250 Unseen Test Samples",
            "30s",
            "Here is the Confusion Matrix evaluated on 1,250 unseen test samples. The model correctly classified 814 Normal/Low stress instances and 250 High stress instances along the principal diagonal. False positives were strictly restricted to 73, and false negatives to 113. This strong diagonal concentration validates that our model achieves high discriminative precision without majority-class bias.",
            "Explain the diagonal: 814 + 250 correct classifications out of 1,250 test samples.",
            "Confirms minimal false positives and false negatives, demonstrating that SMOTE prevented class bias."
        ),
        (
            "Slide 15: Recall & Precision Comparison",
            "Clinical Balance Analysis",
            "30s",
            "In digital healthcare applications, precision and recall must remain in strict equilibrium. Our Stacking Ensemble demonstrates 89.12% Precision and 89.24% Recall. High recall ensures that acute stress episodes are rarely missed, while high precision prevents user notification fatigue caused by false alarms.",
            "High Recall ensures no stressed user is missed; High Precision prevents false alarm fatigue.",
            "Shows that the model is safe and effective for real-world healthcare deployment."
        ),
        (
            "Slide 16: Accuracy Comparison: Base Paper vs Proposed Work",
            "The 12% Accuracy Breakthrough",
            "35s",
            "This slide highlights the primary milestone of our research. While the Elsevier 2026 base paper achieved 77.19% accuracy on smartphone passive sensing, our proposed framework elevates this to 89.24%. This represents an absolute accuracy leap of over 12%, proving that smartphones can achieve wearable-grade precision without requiring any physical bio-sensors.",
            "Deliver with pride and energy! This is your star slide and core scientific contribution.",
            "Visual head-to-head proof of a 12% absolute accuracy leap over published state-of-the-art."
        ),
        (
            "Slide 17: Observation",
            "Key Experimental Findings & Validation",
            "30s",
            "Our primary experimental observations are: 1. Stacking ensembles demonstrate superior predictive stability over single models; 2. 3-hour temporal windowing captures contextual behavioral shifts without overwhelming mobile resources; 3. SMOTE effectively eliminated minority-class degradation; and 4. SHAP feature analysis proved that screen interaction dwell times and environmental Wi-Fi variance are the strongest behavioral predictors of stress.",
            "Summarize the technical validations: Stacking stability, 3-hour windowing, and XAI findings.",
            "Summarizes the practical validations that confirm the framework's effectiveness."
        ),
        (
            "Slide 18: Final Result Summary Dataset",
            "Executive Summary & Project Work - I Conclusion",
            "35s",
            "In summary, evaluated across 6,250 longitudinal samples and 1,250 test instances: Our proposed Stacking Ensemble framework achieved 89.31% test accuracy and an 89.18% F1-score. Our core conclusion is that passive smartphone sensing, augmented by gradient-boosted stacking ensembles and Explainable AI, is a viable, accurate, and completely non-intrusive alternative to wearable bio-sensors.",
            "State final test metrics (89.31% accuracy, 89.18% F1-score) and deliver the concluding finding.",
            "Final conclusive statement demonstrating achievement of all Project Work - I milestones."
        ),
        (
            "Slide 19: Thank You!",
            "Formal Conclusion & Q&A Invitation",
            "10s",
            "Thank you very much for your time and kind attention. I welcome your questions, observations, and valuable feedback.",
            "Smile warmly, maintain confident eye contact, and invite questions.",
            "Polite closing inviting discussion and examiner feedback."
        )
    ]
    
    for s_title, s_theme, s_time, s_script, s_tip, s_concept in slides_content:
        box_content = []
        box_content.append(Paragraph(f"<b>{s_title}</b> &nbsp;|&nbsp; <font color='#0D9488'><b>{s_theme}</b></font> &nbsp;[Time: {s_time}]", h2_style))
        box_content.append(Paragraph("<b>Exact Spoken English Script (Speak this):</b>", ParagraphStyle('Lbl', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8, leading=10, textColor=primary_color)))
        box_content.append(Paragraph(f'"{s_script}"', speech_style))
        box_content.append(Paragraph(f"<b>Presentation Action / Pro-Tip:</b> {s_tip}", ParagraphStyle('Tip', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=dark_neutral)))
        box_content.append(Paragraph(f"<b>Core Concept / Meaning:</b> {s_concept}", ParagraphStyle('Cpt', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=colors.HexColor("#475569"))))
        
        t_box = Table([[box_content]], colWidths=[504])
        t_box.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), light_bg),
            ('BOX', (0,0), (-1,-1), 0.5, border_color),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5)
        ]))
        story.append(KeepTogether(t_box))
        story.append(Spacer(1, 4))
        
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully built: {pdf_filename}")

if __name__ == '__main__':
    build_pdf()
