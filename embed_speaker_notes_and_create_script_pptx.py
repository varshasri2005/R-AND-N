import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

notes_dict = {
    0: (
        "SLIDE 1: TITLE SLIDE (Opening & Formal Greeting) [Time: 20s]\n\n"
        "WHAT TO SPEAK (Exact Spoken English Script):\n"
        "\"A very pleasant morning/afternoon to the respected external examiner, internal dignitaries, industry experts, and my project guide Dr. C. Jamunadevi. "
        "I am Varshasri K, from M.Sc Software Systems. Today, I am presenting my Project Work - I titled 'Smartphone-Based Stress Prediction in Adults Using Stacking Ensembles and Explainable AI'.\"\n\n"
        "PRESENTER TIP: Stand upright with a warm smile, maintain eye contact with all three panel members. Speak with steady volume."
    ),
    1: (
        "SLIDE 2: PROBLEM STATEMENT [Time: 35s]\n\n"
        "OPENING LINE:\n"
        "\"Moving on to the Problem Statement of our research, we identify three critical dimensions:\"\n\n"
        "POINT 1: [Say Heading: First — The Growing Mental Health Crisis]\n"
        "\"Stress is a silent epidemic that severely degrades daily productivity and leads to chronic cardiovascular and neurological complications, making continuous early detection crucial.\"\n\n"
        "POINT 2: [Say Heading: Second — The Wearable Device Bottleneck]\n"
        "\"Existing detection methods rely on intrusive chest straps or wristbands. Users suffer from 'wearable adherence fatigue'—they find it uncomfortable and impractical for 24/7 continuous wear.\"\n\n"
        "POINT 3: [Say Heading: Third — The Accuracy and Explainability Gap]\n"
        "\"Smartphones provide an unobtrusive alternative, but historically they only achieved around 77% accuracy and acted as uninterpretable black boxes. Our project directly bridges this accuracy and transparency gap.\""
    ),
    2: (
        "SLIDE 3: INTRODUCTION (Digital Phenotyping via Smartphone Telemetry) [Time: 35s]\n\n"
        "OPENING LINE:\n"
        "\"In our Introduction, we leverage passive digital phenotyping across five core dimensions:\"\n\n"
        "POINT 1: [Say Heading: The Digital Phenotyping Concept]\n"
        "\"Smartphones act as an omnipresent digital proxy, continuously capturing real-world behavioral and environmental patterns without requiring dedicated hardware.\"\n\n"
        "POINT 2: [Say Heading: The 5 Telemetry Modalities]\n"
        "\"We monitor Screen time and app dwell times, Social communication logs, Physical activity from accelerometers, Spatial mobility through GPS variance, and Environmental context like ambient noise and Wi-Fi stability.\"\n\n"
        "POINT 3: [Say Heading: Our Proposed Solution]\n"
        "\"We apply optimized gradient-boosted trees and Explainable AI (SHAP and LIME) on the StudentLife dataset to predict stress reliably without wearable devices.\""
    ),
    3: (
        "SLIDE 4: OBJECTIVES [Time: 30s]\n\n"
        "OPENING LINE:\n"
        "\"The five primary research objectives of our project are:\"\n\n"
        "POINT 1: [Objective 1 — Intrusiveness Trade-off Analysis]\n"
        "\"To examine whether comfortable smartphone sensing can match the accuracy of restrictive biometric hardware.\"\n\n"
        "POINT 2: [Objective 2 — Baseline Replication]\n"
        "\"To reproduce and evaluate the published baseline models on smartphone and wearable datasets.\"\n\n"
        "POINT 3: [Objective 3 — Ensemble Architecture Development]\n"
        "\"To train optimized tree estimators—XGBoost, LightGBM, and CatBoost—and combine them into a high-performance Stacking Ensemble.\"\n\n"
        "POINT 4: [Objective 4 — Explainability Integration]\n"
        "\"To provide global and local model transparency so clinicians and users understand why a prediction was made.\"\n\n"
        "POINT 5: [Objective 5 — Mobile Edge Deployment]\n"
        "\"To establish a lightweight inference engine suitable for on-device mobile execution.\""
    ),
    4: (
        "SLIDE 5: LITERATURE SURVEY (Base Paper) [Time: 35s]\n\n"
        "OPENING LINE:\n"
        "\"Our primary reference benchmark is published in Elsevier (2026) by Bello-Orgaz et al.:\"\n\n"
        "POINT 1: [Foundational Reference]\n"
        "\"The study analyzed machine learning complexity versus device intrusiveness across wearables and smartphones.\"\n\n"
        "POINT 2: [The Benchmark Performance Gap]\n"
        "\"While chest straps reached 100% and wristbands 98.86%, smartphones only achieved 77.19% F1-score with basic KNN models.\"\n\n"
        "POINT 3: [Core Technical Insight]\n"
        "\"Their findings proved that aggregating features into structured temporal windows outperforms raw time-series data, motivating our 3-hour window design.\""
    ),
    5: (
        "SLIDES 6, 7 & 8: TABLE OF SURVEYED PAPERS (1 to 16) [Time: 45s Total]\n\n"
        "OPENING LINE:\n"
        "\"Across slides 6, 7, and 8, we conducted an exhaustive review of 16 peer-reviewed papers published between 2025 and 2026 across IEEE, ACM, Springer, and Nature. We synthesized four critical research gaps:\"\n\n"
        "GAP 1: [Wearable Adherence Barrier]\n"
        "\"Most studies rely on biometric sensors requiring continuous skin contact, leading to high user drop-out rates.\"\n\n"
        "GAP 2: [Low Accuracy of Mobile Classifiers]\n"
        "\"Prior smartphone studies used simplistic models like single KNN or Random Forest, remaining stuck around 77% accuracy.\"\n\n"
        "GAP 3: [Unaddressed Class Imbalance]\n"
        "\"Real-world stress data is heavily skewed toward low stress; previous works failed to balance distributions effectively.\"\n\n"
        "GAP 4: [Black-Box Opacity]\n"
        "\"Deep learning models offered high computation without interpretable clinical explanations. Our proposed framework addresses every one of these limitations.\""
    ),
    6: (
        "SLIDE 7: TABLE OF SURVEYED PAPERS (CONTINUED - PAPERS 6 to 10)\n\n"
        "TRANSITION LINE:\n"
        "\"Continuing our systematic review on Slide 7, papers 6 through 10 emphasize that physiological sensors alone cannot capture the daily digital habits that trigger acute stress in modern adults. Hence, behavioral telemetry is imperative.\""
    ),
    7: (
        "SLIDE 8: TABLE OF SURVEYED PAPERS (CONTINUED - PAPERS 11 to 16)\n\n"
        "TRANSITION LINE:\n"
        "\"Concluding our survey on Slide 8, papers 11 through 16 confirm that multi-modal stacking and on-device edge execution represent the future frontier of digital mental health, directly validating our proposed methodology.\""
    ),
    8: (
        "SLIDE 9: DATASET DESCRIPTION (StudentLife Dataset & 3-Hour Temporal Matrix) [Time: 35s]\n\n"
        "OPENING LINE:\n"
        "\"Here is the empirical dataset profile utilized in our study:\"\n\n"
        "POINT 1: [Benchmark Dataset Source]\n"
        "\"We used Dartmouth College's StudentLife dataset, capturing 10 weeks of continuous student behavioral telemetry.\"\n\n"
        "POINT 2: [3-Hour Temporal Structuring]\n"
        "\"Raw continuous logs were aggregated into consecutive 3-hour windows, capturing routine shifts across approximately 6,250 observation rows.\"\n\n"
        "POINT 3: [Feature Selection & Balancing]\n"
        "\"We extracted behavioral app metrics and wireless signal stability ratios, isolated the top 500 predictors via ANOVA F-tests, and balanced classes using SMOTE.\""
    ),
    9: (
        "SLIDE 10: PROPOSED METHODOLOGY [Time: 35s]\n\n"
        "OPENING LINE:\n"
        "\"This table outlines our technical methodology pipeline across six core stages:\"\n\n"
        "POINT 1: [Cleaning and Preprocessing]\n"
        "\"Missing values are imputed via KNN, outliers scaled using RobustScaler, and classes balanced with SMOTE while engineering behavioral and stability ratios.\"\n\n"
        "POINT 2: [Selection and Base Models]\n"
        "\"ANOVA F-tests isolate 500 features and RFE distills 25 core features. We train XGBoost, LightGBM, CatBoost, and Extra Trees.\"\n\n"
        "POINT 3: [Stacking and Explainability]\n"
        "\"A Stacking Classifier with a Logistic Regression meta-learner finalizes predictions, while SHAP and LIME provide global and local transparency.\""
    ),
    10: (
        "SLIDE 11: MODULES (The 7 Core Engineering Modules) [Time: 20s]\n\n"
        "OPENING LINE:\n"
        "\"The software architecture is divided into seven sequential engineering modules:\"\n\n"
        "POINT 1: [Data Preparation Tier]\n"
        "\"Modules 1 through 3 handle data ingestion, missing value cleaning, outlier normalization, and behavioral feature extraction.\"\n\n"
        "POINT 2: [Intelligence Tier]\n"
        "\"Module 4 trains base gradient-boosted trees and the stacking meta-learner, while Module 5 integrates SHAP and LIME.\"\n\n"
        "POINT 3: [Validation & Delivery Tier]\n"
        "\"Module 6 validates test metrics, and Module 7 serializes the pipeline into ONNX/TFLite for lightweight mobile deployment.\""
    ),
    11: (
        "SLIDE 12: ARCHITECTURE (Figure 4.1 System Architecture Flowchart) [Time: 40s]\n\n"
        "OPENING LINE:\n"
        "\"Figure 4.1 illustrates our complete system architecture design:\"\n\n"
        "POINT 1: [Ingestion and Target Mapping]\n"
        "\"Passive mobile sensor telemetry and EMA surveys flow through cleaning, where 3-class survey ratings are mapped into binary Normal/Low vs High Stress.\"\n\n"
        "POINT 2: [Feature Extraction & Base Learners]\n"
        "\"Behavioral and contextual stability metrics feed five base learners: SVM, LightGBM, XGBoost, Extra Trees, and CatBoost.\"\n\n"
        "POINT 3: [Meta-Learner Classification]\n"
        "\"Out-of-fold probability vectors are passed to our Logistic Regression Meta-Learner, which optimizes the decision boundary to generate the final stress prediction.\""
    ),
    12: (
        "SLIDE 13: ACCURACY & F1-SCORE METRICS ACROSS MODELS [Time: 35s]\n\n"
        "OPENING LINE:\n"
        "\"This bar chart compares Accuracy and F1-Score across all models on the 3-hour dataset:\"\n\n"
        "POINT 1: [The Top Performer — Stacking Ensemble]\n"
        "\"Our Stacking Ensemble achieved the highest benchmark at 89.24% accuracy and 88.91% F1-score, confirming the benefit of meta-learning.\"\n\n"
        "POINT 2: [Top Standalone Model — CatBoost]\n"
        "\"CatBoost proved to be the strongest single algorithm at 88.63%, excelling on heterogeneous and categorical sensor data.\"\n\n"
        "POINT 3: [Base Learner Clustering]\n"
        "\"The remaining tree ensembles clustered around 84% to 85%, significantly outperforming the baseline SVM at 83.44%.\""
    ),
    13: (
        "SLIDE 14: STACKING ENSEMBLE CONFUSION MATRIX (1,250 Test Samples) [Time: 30s]\n\n"
        "OPENING LINE:\n"
        "\"Here is the Confusion Matrix evaluated on 1,250 unseen test samples:\"\n\n"
        "POINT 1: [Strong Diagonal Concentration]\n"
        "\"The model accurately classified 814 Normal/Low stress samples and 250 High stress samples, demonstrating high discriminative accuracy.\"\n\n"
        "POINT 2: [Low Error Distribution]\n"
        "\"With only 73 false alarms and 113 missed instances out of 1,250 samples, this confirms that SMOTE successfully eliminated majority-class bias.\""
    ),
    14: (
        "SLIDE 15: RECALL & PRECISION COMPARISON (Clinical Balance Analysis) [Time: 30s]\n\n"
        "OPENING LINE:\n"
        "\"In digital healthcare, precision and recall must remain in strict equilibrium:\"\n\n"
        "POINT 1: [High Clinical Recall: 89.24%]\n"
        "\"A recall of 89.24% ensures that users undergoing acute mental stress are rarely missed by the screening system.\"\n\n"
        "POINT 2: [High Clinical Precision: 89.12%]\n"
        "\"A precision of 89.12% prevents notification fatigue by ensuring that stress warnings are highly trustworthy and free from false alarms.\""
    ),
    15: (
        "SLIDE 16: ACCURACY COMPARISON: BASE PAPER VS PROPOSED WORK [Time: 35s]\n\n"
        "OPENING LINE:\n"
        "\"This chart demonstrates the central breakthrough of our project:\"\n\n"
        "POINT 1: [The Published Baseline]\n"
        "\"The published Elsevier 2026 benchmark achieved only 77.19% accuracy using conventional classifiers on passive smartphone telemetry.\"\n\n"
        "POINT 2: [Our 12% Accuracy Breakthrough]\n"
        "\"Our Stacking Ensemble elevates smartphone accuracy to 89.24%—an absolute leap of over 12%, proving smartphones can achieve wearable-grade precision.\""
    ),
    16: (
        "SLIDE 17: OBSERVATION (Key Experimental Findings) [Time: 30s]\n\n"
        "OPENING LINE:\n"
        "\"From our experimental findings, four key observations emerge:\"\n\n"
        "POINT 1: [Stacking Stability & Temporal Windowing]\n"
        "\"Stacking ensembles consistently outperform single models, and 3-hour windowing captures contextual behavioral shifts efficiently.\"\n\n"
        "POINT 2: [SMOTE Balancing & SHAP Explainability]\n"
        "\"SMOTE eliminated class skewness, while SHAP proved that continuous app usage duration and Wi-Fi stability are the primary predictors of human stress.\""
    ),
    17: (
        "SLIDE 18: FINAL RESULT SUMMARY DATASET (Executive Summary) [Time: 35s]\n\n"
        "OPENING LINE:\n"
        "\"To conclude the evaluation of our proposed framework:\"\n\n"
        "POINT 1: [Empirical Validation Scope]\n"
        "\"Validated on 6,250 temporal samples and evaluated on 1,250 hold-out test instances with Top 500 ANOVA features.\"\n\n"
        "POINT 2: [State-of-the-Art Results]\n"
        "\"Our Stacking Ensemble achieved 89.31% accuracy and an 89.18% F1-score with balanced precision and recall.\"\n\n"
        "POINT 3: [Final Conclusive Takeaway]\n"
        "\"We have proven that smartphone passive sensing combined with stacking ensembles is a viable, non-intrusive alternative to wearable bio-sensors.\""
    ),
    18: (
        "SLIDE 19: THANK YOU! [Time: 10s]\n\n"
        "WHAT TO SPEAK:\n"
        "\"Thank you very much for your time and kind attention. I am now open to your valuable observations, questions, and guidance.\""
    )
}

def update_existing_pptx():
    src_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\23ISR060 .pptx"
    dst_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\23ISR060_with_Speaker_Notes.pptx"
    prs = Presentation(src_path)
    
    for i, slide in enumerate(prs.slides):
        if i in notes_dict:
            notes_slide = slide.notes_slide
            text_frame = notes_slide.notes_text_frame
            text_frame.text = notes_dict[i]
            
    prs.save(dst_path)
    print(f"Updated presentation with speaker notes saved to: {dst_path}")

def create_script_slides_pptx():
    deck_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Varshasri_Presentation_Script_Slides.pptx"
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]
    
    PRIMARY = RGBColor(30, 58, 138)    # Navy #1E3A8A
    SECONDARY = RGBColor(13, 148, 136) # Teal #0D9488
    DARK = RGBColor(31, 41, 55)        # Slate #1F2937
    LIGHT_BG = RGBColor(248, 250, 252) # Slate-50 #F8FAFC
    CARD_BG = RGBColor(239, 246, 255)  # Blue-50 #EFF6FF
    WHITE = RGBColor(255, 255, 255)
    MUTED = RGBColor(100, 116, 139)

    slides_structured = [
        ("Slide 1: Title Slide", "Opening & Formal Greeting", "20s", [
            ("Greeting & Introduction", "A very pleasant morning/afternoon to the respected external examiner, internal dignitaries, industry experts, and my project guide Dr. C. Jamunadevi. I am Varshasri K, from M.Sc Software Systems."),
            ("Project Title Announcement", "Today, I am presenting my Project Work - I titled 'Smartphone-Based Stress Prediction in Adults Using Stacking Ensembles and Explainable AI'."),
            ("Presenter Action", "Stand upright with a warm smile, maintain eye contact with all panel members, and speak with steady confidence.")
        ]),
        ("Slide 2: Problem Statement", "Clinical Motivation & Existing Bottlenecks", "35s", [
            ("Point 1 — Growing Mental Health Crisis", "Stress is a silent epidemic that severely degrades daily productivity and leads to chronic cardiovascular and neurological complications, making continuous early detection crucial."),
            ("Point 2 — The Wearable Device Bottleneck", "Existing detection methods rely on intrusive chest straps or wristbands. Users suffer from 'wearable adherence fatigue'—they find it uncomfortable and impractical for 24/7 continuous wear."),
            ("Point 3 — The Accuracy & Explainability Gap", "Smartphones provide an unobtrusive alternative, but historically they only achieved around 77% accuracy and acted as uninterpretable black boxes. Our project directly bridges this accuracy and transparency gap.")
        ]),
        ("Slide 3: Introduction", "Digital Phenotyping via Smartphone Telemetry", "35s", [
            ("The Digital Phenotyping Concept", "Smartphones act as an omnipresent digital proxy, continuously capturing real-world behavioral and environmental patterns without requiring dedicated hardware."),
            ("The 5 Telemetry Modalities", "We monitor Screen time and app dwell times, Social communication logs, Physical activity from accelerometers, Spatial mobility through GPS variance, and Environmental context like ambient noise and Wi-Fi stability."),
            ("Our Proposed Solution", "We apply optimized gradient-boosted trees and Explainable AI (SHAP and LIME) on the StudentLife dataset to predict stress reliably without wearable devices.")
        ]),
        ("Slide 4: Objectives", "Research Objectives & Scope", "30s", [
            ("Objective 1 & 2: Trade-off & Baseline", "Analyze the trade-off between device intrusiveness and performance, and reproduce baseline models on smartphone and wearable datasets."),
            ("Objective 3: Ensemble Architecture", "Train optimized tree estimators—XGBoost, LightGBM, and CatBoost—and combine them into a high-performance Stacking Ensemble."),
            ("Objective 4 & 5: XAI & Edge Deployment", "Integrate SHAP and LIME for transparent decision boundaries, and establish a lightweight framework suitable for mobile edge deployment.")
        ]),
        ("Slide 5: Literature Survey (Base Paper)", "Foundational Reference Benchmark", "35s", [
            ("Foundational Reference", "Published in Elsevier's Biomedical Signal Processing and Control (2026) by Bello-Orgaz et al., analyzing ML complexity versus device intrusiveness."),
            ("The Performance Gap (77% vs 100%)", "While chest straps reached 100% and wristbands 98.86%, smartphones only achieved 77.19% F1-score with basic KNN models."),
            ("Core Technical Insight", "Their findings proved that aggregating features into structured temporal windows outperforms raw time-series data, motivating our 3-hour window design.")
        ]),
        ("Slides 6, 7 & 8: Table of Surveyed Papers", "Systematic Review of 16 Landmark Papers", "45s", [
            ("Gap 1: Wearable Adherence Barrier", "Most studies rely on biometric sensors requiring continuous skin contact, leading to high user drop-out rates."),
            ("Gap 2: Low Accuracy of Mobile Classifiers", "Prior smartphone studies used simplistic models like single KNN or Random Forest, remaining stuck around 77% accuracy."),
            ("Gap 3 & 4: Imbalance & Black-Box Opacity", "Real-world stress data is heavily skewed toward low stress, and deep neural nets lack clinical interpretability. Our proposed framework resolves all four gaps.")
        ]),
        ("Slide 9: Dataset Description", "StudentLife Dataset & 3-Hour Temporal Matrix", "35s", [
            ("Benchmark Dataset Source", "We used Dartmouth College's StudentLife dataset, capturing 10 weeks of continuous student behavioral telemetry."),
            ("3-Hour Temporal Window Matrix", "Raw continuous logs were aggregated into consecutive 3-hour windows, capturing routine shifts across ~6,250 observation rows."),
            ("Feature Selection & SMOTE Balancing", "We extracted behavioral app metrics and wireless signal stability ratios, isolated the top 500 predictors via ANOVA F-tests, and balanced classes using SMOTE.")
        ]),
        ("Slide 10: Proposed Methodology", "Component Pipeline Specifications", "35s", [
            ("Cleaning & Normalization", "Missing values are imputed via KNN, outliers scaled using RobustScaler, and classes balanced with SMOTE while engineering behavioral and stability ratios."),
            ("Selection & Base Ensembles", "ANOVA F-tests isolate 500 features and RFE distills 25 core features. We train XGBoost, LightGBM, CatBoost, and Extra Trees."),
            ("Stacking & Explainable AI", "A Stacking Classifier with a Logistic Regression meta-learner finalizes predictions, while SHAP and LIME provide global and local transparency.")
        ]),
        ("Slide 11: Modules", "The 7 Core Engineering Modules", "20s", [
            ("Data Preparation Tier (Mod 1-3)", "Modules 1 through 3 handle data ingestion, missing value cleaning, outlier normalization, and behavioral feature extraction."),
            ("Intelligence Tier (Mod 4-5)", "Module 4 trains base gradient-boosted trees and the stacking meta-learner, while Module 5 integrates SHAP and LIME."),
            ("Validation & Delivery (Mod 6-7)", "Module 6 validates test metrics, and Module 7 serializes the pipeline into ONNX/TFLite for lightweight mobile deployment.")
        ]),
        ("Slide 12: Architecture", "Figure 4.1 System Architecture Flowchart", "40s", [
            ("Ingestion & Target Mapping", "Passive mobile sensor telemetry and EMA surveys flow through cleaning, where 3-class survey ratings are mapped into binary Normal/Low vs High Stress."),
            ("Feature Extraction & Base Models", "Behavioral and contextual stability metrics feed five base learners: SVM, LightGBM, XGBoost, Extra Trees, and CatBoost."),
            ("Stacking Meta-Learner Classification", "Out-of-fold probability vectors are passed to our Logistic Regression Meta-Learner, which optimizes the decision boundary to generate the final stress prediction.")
        ]),
        ("Slide 13: Accuracy & F1-Score Metrics", "Model Benchmark Comparison", "35s", [
            ("Top Performer — Stacking Ensemble", "Our Stacking Ensemble achieved the highest benchmark at 89.24% accuracy and 88.91% F1-score, confirming the benefit of meta-learning."),
            ("Top Standalone Model — CatBoost", "CatBoost proved to be the strongest single algorithm at 88.63%, excelling on heterogeneous and categorical sensor data."),
            ("Base Learner Performance", "Extra Trees (85.21%), XGBoost (84.40%), and LightGBM (84.16%) clustered closely, all outperforming the baseline SVM at 83.44%.")
        ]),
        ("Slide 14: Confusion Matrix", "1,250 Unseen Test Samples Validation", "30s", [
            ("Strong Diagonal Concentration", "The model accurately classified 814 Normal/Low stress samples and 250 High stress samples, demonstrating high discriminative accuracy."),
            ("Low Error Distribution", "With only 73 false alarms and 113 missed instances out of 1,250 samples, this confirms that SMOTE successfully eliminated majority-class bias.")
        ]),
        ("Slide 15: Recall & Precision Comparison", "Clinical Balance Analysis", "30s", [
            ("High Clinical Recall (89.24%)", "A recall of 89.24% ensures that users undergoing acute mental stress are rarely missed by the screening system."),
            ("High Clinical Precision (89.12%)", "A precision of 89.12% prevents notification fatigue by ensuring that stress warnings are highly trustworthy and free from false alarms.")
        ]),
        ("Slide 16: Base Paper vs Proposed Work", "The 12% Accuracy Breakthrough", "35s", [
            ("The Published Baseline (77.19%)", "The published Elsevier 2026 benchmark achieved only 77.19% accuracy using conventional classifiers on passive smartphone telemetry."),
            ("Our Proposed Breakthrough (89.24%)", "Our Stacking Ensemble framework elevates smartphone accuracy to 89.24%—an absolute leap of over 12%, proving smartphones can achieve wearable-grade precision.")
        ]),
        ("Slide 17: Observation", "Key Experimental Findings", "30s", [
            ("Stacking Stability & Windowing", "Stacking ensembles consistently outperform single models, and 3-hour windowing captures contextual behavioral shifts efficiently."),
            ("SMOTE Balancing & SHAP Insights", "SMOTE eliminated class skewness, while SHAP proved that continuous app usage duration and Wi-Fi stability are the primary predictors of human stress.")
        ]),
        ("Slide 18: Final Result Summary Dataset", "Executive Summary & Conclusion", "35s", [
            ("Empirical Validation Scope", "Validated on 6,250 temporal samples and evaluated on 1,250 hold-out test instances with Top 500 ANOVA features."),
            ("State-of-the-Art Benchmark", "Our Stacking Ensemble achieved 89.31% accuracy and an 89.18% F1-score with balanced precision and recall."),
            ("Core Concluding Finding", "We have proven that smartphone passive sensing combined with stacking ensembles is a viable, non-intrusive alternative to wearable bio-sensors.")
        ]),
        ("Slide 19: Thank You!", "Formal Conclusion & Viva Discussion", "10s", [
            ("Formal Closing Courtesy", "Thank you very much for your time and kind attention. I am now open to your valuable observations, questions, and guidance.")
        ])
    ]

    for title, theme, duration, cards in slides_structured:
        slide = prs.slides.add_slide(blank_layout)
        
        # Background rect
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = LIGHT_BG
        bg.line.fill.background()
        
        # Top banner
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.5), Inches(11.733), Inches(1.1))
        banner.fill.solid()
        banner.fill.fore_color.rgb = PRIMARY
        banner.line.fill.background()
        
        tb = banner.text_frame
        tb.word_wrap = True
        p1 = tb.paragraphs[0]
        p1.text = f"{title.upper()}  |  {theme}"
        p1.font.bold = True
        p1.font.size = Pt(20)
        p1.font.color.rgb = WHITE
        
        p2 = tb.add_paragraph()
        p2.text = f"Varshasri K (23ISR060) - Project Work - I Viva Voce Guide  |  Recommended Spoken Duration: {duration}"
        p2.font.size = Pt(11)
        p2.font.color.rgb = SECONDARY
        
        # Card positions
        num_cards = len(cards)
        card_w = Inches(11.733)
        if num_cards == 1:
            card_h = Inches(4.5)
            positions = [Inches(1.8)]
        elif num_cards == 2:
            card_h = Inches(2.3)
            positions = [Inches(1.8), Inches(4.3)]
        else:
            card_h = Inches(1.55)
            positions = [Inches(1.8), Inches(3.5), Inches(5.2)]
            
        for idx, (c_head, c_body) in enumerate(cards[:3]):
            c_top = positions[idx]
            card_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), c_top, card_w, card_h)
            card_shape.fill.solid()
            card_shape.fill.fore_color.rgb = CARD_BG
            card_shape.line.color.rgb = PRIMARY
            card_shape.line.width = Pt(1)
            
            ctb = card_shape.text_frame
            ctb.word_wrap = True
            cp1 = ctb.paragraphs[0]
            cp1.text = f"👉 SAY HEADING: {c_head}"
            cp1.font.bold = True
            cp1.font.size = Pt(13)
            cp1.font.color.rgb = PRIMARY
            
            cp2 = ctb.add_paragraph()
            cp2.text = f"\" {c_body} \""
            cp2.font.italic = True
            cp2.font.size = Pt(12)
            cp2.font.color.rgb = DARK
            
    prs.save(deck_path)
    print(f"Created dedicated script slides deck at: {deck_path}")

if __name__ == '__main__':
    update_existing_pptx()
    create_script_slides_pptx()
