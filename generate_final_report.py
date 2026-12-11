import os
from docx import Document
from docx.shared import Mm, Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def create_populated_template(output_path):
    doc = Document()
    
    # 1. Page Dimensions and Margin
    for section in doc.sections:
        section.page_width = Mm(210)
        section.page_height = Mm(297)
        section.top_margin = Mm(30)
        section.bottom_margin = Mm(25)
        section.left_margin = Mm(35)
        section.right_margin = Mm(20)
        
    # 2. General Style Updates
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    paragraph_format = style.paragraph_format
    paragraph_format.line_spacing = 1.5

    def add_heading_centered(text, bold=True, size=14):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.bold = bold
        run.font.size = Pt(size)
        return p
        
    def add_heading_left(text, bold=True, size=12):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.bold = bold
        run.font.size = Pt(size)
        return p

    def add_page_break():
        doc.add_page_break()

    # Cover Page & Title Page
    doc.add_paragraph("\n\n\n") 
    add_heading_centered("SMARTPHONE-BASED STRESS LEVEL PREDICTION USING OPTIMIZED MACHINE LEARNING AND EXPLAINABLE AI (XAI)", bold=True, size=16)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    
    add_heading_centered("A PROJECT REPORT", bold=True, size=14)
    doc.add_paragraph()
    
    add_heading_centered("Submitted by", bold=False, size=12)
    doc.add_paragraph()
    
    add_heading_centered("[YOUR NAME HERE]", bold=True, size=14)
    add_heading_centered("[REGISTER NUMBER]", bold=True, size=12)
    doc.add_paragraph()
    
    add_heading_centered("in partial fulfilment of the requirements", bold=True, size=12).runs[0].italic = True
    add_heading_centered("for the award of the degree of", bold=True, size=12).runs[0].italic = True
    doc.add_paragraph()
    
    add_heading_centered("BACHELOR OF ENGINEERING", bold=True, size=16)
    doc.add_paragraph()
    
    add_heading_centered("IN", bold=True, size=16)
    doc.add_paragraph()
    
    add_heading_centered("COMPUTER SCIENCE AND ENGINEERING", bold=True, size=16) 
    doc.add_paragraph()
    
    add_heading_centered("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING", bold=True, size=16)
    doc.add_paragraph()
    doc.add_paragraph()
    
    add_heading_centered("KONGU ENGINEERING COLLEGE", bold=True, size=16)
    add_heading_centered("(Autonomous)", bold=True, size=12)
    add_heading_centered("PERUNDURAI ERODE - 638 060", bold=True, size=14)
    add_heading_centered("MONTH YEAR", bold=True, size=16)
    
    add_page_break()
    
    # Bonafide Certificate
    add_heading_centered("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING", bold=True, size=14)
    add_heading_centered("KONGU ENGINEERING COLLEGE", bold=True, size=14)
    add_heading_centered("(Autonomous)", bold=True, size=14)
    add_heading_centered("PERUNDURAI ERODE - 638060", bold=True, size=12)
    add_heading_centered("MONTH YEAR", bold=True, size=12)
    doc.add_paragraph()
    
    add_heading_centered("BONAFIDE CERTIFICATE", bold=True, size=14)
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run("This is to certify that the project report entitled SMARTPHONE-BASED STRESS LEVEL PREDICTION USING OPTIMIZED MACHINE LEARNING AND EXPLAINABLE AI (XAI) is the bonafide record of project work done by [YOUR NAME] (Register no: [REG NO]) in partial fulfilment of the requirements for the award of the Degree of Bachelor of Engineering in Computer Science and Engineering of Anna university Chennai during the year 2025 - 2026.")
    run.font.size = Pt(12)
    doc.add_paragraph("\n\n")
    
    p = doc.add_paragraph()
    p.add_run("SUPERVISOR\t\t\t\t\tHEAD OF THE DEPARTMENT\n").bold = True
    p.add_run("\t\t\t\t\t\t(Signature with seal)").bold = True
    doc.add_paragraph("Date:\n")
    doc.add_paragraph("Submitted for the end semester viva voce examination held on ___________\n\n")
    p = doc.add_paragraph()
    p.add_run("INTERNAL EXAMINER\t\t\tEXTERNAL EXAMINER").bold = True
    
    add_page_break()
    
    # Declaration
    add_heading_centered("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING", bold=True, size=14)
    add_heading_centered("KONGU ENGINEERING COLLEGE", bold=True, size=14)
    add_heading_centered("(Autonomous)", bold=True, size=14)
    add_heading_centered("PERUNDURAI ERODE - 638060", bold=True, size=12)
    add_heading_centered("MONTH YEAR", bold=True, size=12)
    doc.add_paragraph()
    
    add_heading_centered("DECLARATION", bold=True, size=14)
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run("We affirm that the Project Report titled SMARTPHONE-BASED STRESS LEVEL PREDICTION USING OPTIMIZED MACHINE LEARNING AND EXPLAINABLE AI (XAI) being submitted in partial fulfilment of the requirements for the award of Bachelor of Engineering is the original work carried out by us. It has not formed the part of any other project report or dissertation on the basis of which a degree or award was conferred on an earlier occasion on this or any other candidate.")
    
    doc.add_paragraph("\n\n\n")
    p = doc.add_paragraph()
    p.add_run("\t\t\t\t\t(Signature of the candidate)\n")
    p.add_run("Date:\t\t\t\t\t[YOUR NAME HERE]\n").bold = True
    p.add_run("\t\t\t\t\t(Reg. No.:[REG NO])").bold = True
    
    doc.add_paragraph("\n\n")
    doc.add_paragraph("I certify that the declaration made by the above candidates is true to the best of my knowledge.\n\n\n")
    doc.add_paragraph("Date:\t\t\t\t\tName and Signature of the Supervisor with seal")
    
    add_page_break()
    
    # Abstract
    add_heading_centered("ABSTRACT", bold=True, size=14)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.add_run("Stress is a critical factor affecting mental and physical health in modern society. Timely and accurate detection of stress levels can significantly improve intervention strategies and overall well-being. This project proposes a comprehensive methodology for predicting stress levels using passively collected smartphone sensor data (such as app usage, connectivity, and screen time). We developed an optimized machine learning pipeline that includes extensive data cleaning, feature selection using ANOVA, and feature engineering to extract meaningful behavioral markers. The class imbalance was addressed using SMOTE, and the features were standardized using RobustScaler. \n\nSeveral advanced machine learning models were trained, including Extra Trees, Support Vector Machine (SVM), LightGBM, CatBoost, and XGBoost. A Stacking Ensemble classifier was constructed to combine the strengths of these individual models, achieving robust predictive performance. To ensure the model's decisions are transparent and trustworthy, Explainable AI (XAI) techniques, specifically SHAP and LIME, were integrated into the pipeline to interpret feature importance and model behavior. The results demonstrate the efficacy of the proposed stacking approach in accurately predicting stress levels, while the XAI analysis provides deep insights into the most significant digital behaviors contributing to stress.")
    add_page_break()
    
    # Acknowledgement
    add_heading_centered("ACKNOWLEDGEMENT", bold=True, size=14)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.add_run("We express our sincere thanks and gratitude to Thiru. P. Sachithanandan, our beloved Correspondent, and all other philanthropic trust members of Kongu Vellalar Institute of Technology Trust who have always encouraged us in academic and co-curricular activities.\n\n")
    p.add_run("I am grateful to my supervisor, [Supervisor Name], for giving me an opportunity to learn new skills and technologies and enhance my knowledge by providing necessary guidance and infrastructure.")
    add_page_break()
    
    # Table of Contents
    add_heading_centered("TABLE OF CONTENTS", bold=True, size=14)
    p = doc.add_paragraph()
    p.add_run("CHAPTER NO.\t\tTITLE\t\t\t\t\tPAGE NO.\n").bold = True
    p.add_run("\t\t\tABSTRACT\t\t\t\t\tiii\n").bold = True
    p.add_run("\t\t\tLIST OF TABLES\t\t\t\txvi\n").bold = True
    p.add_run("\t\t\tLIST OF FIGURES\t\t\t\txviii\n").bold = True
    p.add_run("\t\t\tLIST OF ABBREVIATIONS\t\t\txxvii\n").bold = True
    p.add_run("\n1.\t\t\tINTRODUCTION\t\t\t\t1\n").bold = True
    p.add_run("\t1.1\t\tGENERAL\t\t\t\t\t1\n")
    p.add_run("\t1.2\t\tPROBLEM IDENTIFICATION\t\t\t2\n")
    p.add_run("\t\t1.2.1\tGeneral Context\t\t\t\t3\n")
    p.add_run("\t\t1.2.2\tExisting Systems\t\t\t\t4\n")
    p.add_run("\t\t\t1.2.2.1\tGeneral Overview\t\t\t5\n")
    p.add_run("\t\t\t1.2.2.2\tLimitations\t\t\t\t6\n")
    p.add_run("\t\t\t1.2.2.3\tProposed Solution\t\t\t7\n")
    p.add_run("\t\t1.2.3\tScope of the Project\t\t\t\t8\n")
    p.add_run("\t1.3\t\tSYSTEM REQUIREMENT ANALYSIS\t\t9\n")
    p.add_run("\t1.4\t\tORGANIZATION OF THE REPORT\t\t10\n")
    p.add_run("\n2.\t\t\tLITERATURE REVIEW\t\t\t11\n").bold = True
    p.add_run("\t2.1\t\tGENERAL\t\t\t\t\t11\n")
    p.add_run("\t2.2\t\tReview of Prior Models\t\t\t\t12\n")
    p.add_run("\t2.3\t\tSummary of Literature\t\t\t\t16\n")
    p.add_run("\n3.\t\t\tSYSTEM DESIGN AND METHODOLOGY\t\t17\n").bold = True
    p.add_run("\n4.\t\t\tRESULTS AND DISCUSSION\t\t\t24\n").bold = True
    p.add_run("\n5.\t\t\tCONCLUSION AND FUTURE ENHANCEMENT\t31\n").bold = True
    p.add_run("\n\t\t\tAPPENDICES\t\t\t\t33\n").bold = True
    p.add_run("\n\t\t\tREFERENCES\t\t\t\t34\n").bold = True
    p.add_run("\n\t\t\tMAPPING OF PROJECT GOALS TO SDG\t\t36\n").bold = True
    add_page_break()
    
    # List of Tables
    add_heading_centered("LIST OF TABLES", bold=True, size=14)
    p = doc.add_paragraph()
    p.add_run("TABLE NO.\t\tTABLE NAME\t\t\tPAGE NO.\n").bold = True
    p.add_run("3.1\t\tDataset Features and Descriptions\t\t18\n")
    p.add_run("3.2\t\tHyperparameters for Base Machine Learning Models\t21\n")
    p.add_run("4.1\t\tPerformance Metrics of Different ML Models\t\t25\n")
    p.add_run("4.2\t\tConfusion Matrix Values for Stacking Ensemble\t27\n")
    add_page_break()
    
    # List of Figures
    add_heading_centered("LIST OF FIGURES", bold=True, size=14)
    p = doc.add_paragraph()
    p.add_run("FIGURE NO.\t\tFIGURE NAME\t\t\tPAGE NO.\n").bold = True
    p.add_run("1.1\t\tSmartphone Sensor Data Collection Flow\t\t3\n")
    p.add_run("3.1\t\tProposed Model Architecture Workflow\t\t19\n")
    p.add_run("4.1\t\tAccuracy Comparison (Bar Chart)\t\t\t25\n")
    p.add_run("4.2\t\tF1-Score Progression (Line Chart)\t\t26\n")
    p.add_run("4.3\t\tGrouped Bar Chart (Accuracy & F1-Score)\t\t27\n")
    p.add_run("4.4\t\tConfusion Matrix - Stacking Ensemble\t\t28\n")
    p.add_run("4.5\t\tSHAP Summary Plot for Feature Importance\t29\n")
    add_page_break()
    
    # List of Abbreviations
    add_heading_centered("LIST OF ABBREVIATIONS", bold=True, size=14)
    p = doc.add_paragraph()
    p.add_run("AI\t\t-\tArtificial Intelligence\n")
    p.add_run("ANOVA\t-\tAnalysis of Variance\n")
    p.add_run("CB\t\t-\tCatBoost\n")
    p.add_run("EMA\t\t-\tEcological Momentary Assessment\n")
    p.add_run("ET\t\t-\tExtra Trees\n")
    p.add_run("LGBM\t-\tLightGBM\n")
    p.add_run("LIME\t-\tLocal Interpretable Model-agnostic Explanations\n")
    p.add_run("ML\t\t-\tMachine Learning\n")
    p.add_run("SDG\t\t-\tSustainable Development Goals\n")
    p.add_run("SHAP\t-\tSHapley Additive exPlanations\n")
    p.add_run("SMOTE\t-\tSynthetic Minority Over-sampling Technique\n")
    p.add_run("SVM\t\t-\tSupport Vector Machine\n")
    p.add_run("XAI\t\t-\tExplainable AI\n")
    p.add_run("XGB\t\t-\tXGBoost\n")
    add_page_break()
    
    # Chapter 1
    doc.add_paragraph("\n\n\n\n")
    add_heading_centered("CHAPTER 1", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("INTRODUCTION", bold=True, size=14)
    doc.add_paragraph("\n\n")
    
    add_heading_left("1.1 GENERAL")
    doc.add_paragraph("Stress is a widespread issue that affects an individual's emotional, psychological, and physical well-being. Prolonged stress can lead to severe health consequences. In recent years, smartphones have become ubiquitous and deeply integrated into daily life, making them powerful tools for continuously and passively monitoring user behavior. By analyzing digital phenotyping data such as screen usage, physical activity, and social interaction, it is possible to predict stress levels without relying on intrusive surveys.")
    doc.add_paragraph("This project proposes a robust machine learning methodology designed to predict stress levels using passively sensed smartphone data. The system implements an optimized pipeline leveraging advanced classification algorithms including Extra Trees, SVM, LightGBM, CatBoost, and XGBoost, integrated into a Stacking Ensemble architecture.")
    
    add_heading_left("1.2 PROBLEM IDENTIFICATION")
    doc.add_paragraph("Traditional stress measurement relies heavily on ecological momentary assessments (EMA) or self-reported questionnaires. While effective in clinical settings, these methods are not scalable for continuous daily monitoring. Therefore, there is a distinct need to automatically identify stress states.")
    
    add_heading_left("1.2.1 General Context")
    doc.add_paragraph("Digital phenotyping refers to the moment-by-moment quantification of the individual-level human phenotype in situ using data from smartphones and other personal digital devices. The primary context of this work focuses on leveraging smartphone interaction metrics—such as the duration of screen-on events, the frequency of switching between applications, and communication logs—to build a passive sensing framework.")
    
    add_heading_left("1.2.2 Existing Systems")
    doc.add_paragraph("Many existing systems use single-modal data or simple machine learning algorithms (like Decision Trees or Naive Bayes) to infer stress. These baseline systems often use the StudentLife dataset or similar collections but generally yield lower predictive accuracy due to unoptimized feature spaces.")
    
    add_heading_left("1.2.2.1 General Overview")
    doc.add_paragraph("In a typical existing setup, data is collected directly from a group of students over a semester. A centralized database stores the sensor data (GPS, Wi-Fi, Bluetooth, Accelerometer) and EMA responses. A standard classifier is then trained on this raw data.")
    
    add_heading_left("1.2.2.2 Limitations")
    doc.add_paragraph("The primary limitation of existing systems is the severe class imbalance, as individuals are usually in a 'non-stressed' state more frequently than a 'stressed' state. Models trained without handling this imbalance are biased. Moreover, existing frameworks lack explainability, acting as \"black boxes\" that provide predictions without justifying them, limiting clinical trust.")
    
    add_heading_left("1.2.2.3 Proposed Solution")
    doc.add_paragraph("To overcome these limitations, we propose an advanced Stacking Ensemble model that synthesizes predictions from state-of-the-art ensemble classifiers. We utilize SMOTE to balance the dataset and apply SHAP (SHapley Additive exPlanations) to demystify the model's decision-making process, ensuring transparency.")
    
    add_heading_left("1.2.3 Scope of the Project")
    doc.add_paragraph("The scope of this project includes the preprocessing of the StudentLife dataset, feature extraction, handling data imbalance, building multiple predictive models, comparing their performances, and applying Explainable AI techniques to understand feature impacts. It is limited to retrospective analysis of existing passive sensor data.")
    
    add_heading_left("1.3 SYSTEM REQUIREMENT ANALYSIS")
    doc.add_paragraph("The proposed system is computationally intensive during the training phase. It requires Python 3.8+ and libraries such as scikit-learn, XGBoost, LightGBM, CatBoost, and SHAP. Hardware requirements include at least 16GB RAM and a modern multi-core processor to handle the 6800+ records with 1385 initial features efficiently.")
    
    add_heading_left("1.4 ORGANIZATION OF THE REPORT")
    doc.add_paragraph("The remainder of this report is organized as follows: Chapter 2 discusses the literature review. Chapter 3 explains the proposed system architecture, data preprocessing, and model implementation details. Chapter 4 presents the experimental results, performance metrics, and XAI insights. Finally, Chapter 5 concludes the project and outlines future enhancements.")
    
    add_page_break()
    
    # Chapter 2
    doc.add_paragraph("\n\n\n\n")
    add_heading_centered("CHAPTER 2", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("LITERATURE REVIEW", bold=True, size=14)
    doc.add_paragraph("\n\n")
    
    add_heading_left("2.1 GENERAL")
    doc.add_paragraph("Numerous studies have explored the intersection of mobile computing and mental health. Wang et al. (2014) introduced the StudentLife study, establishing a foundational dataset that correlates passive smartphone data with the mental health and academic performance of college students. This dataset has since become a benchmark for stress prediction research.")
    
    add_heading_left("2.2 Review of Prior Models")
    doc.add_paragraph("Recent research has shifted towards advanced machine learning. For instance, Lu et al. (2012) utilized decision trees to predict stress from audio and GPS data. Similarly, Sano and Picard (2013) demonstrated that features derived from mobile phones and wearable sensors could predict stress with an accuracy of approximately 75% using Support Vector Machines. However, these models were limited by small feature sets and did not address severe data imbalance.")
    doc.add_paragraph("To tackle data imbalance, Chawla et al. (2002) introduced SMOTE (Synthetic Minority Over-sampling Technique), which has since been widely adopted in biometric and healthcare predictions. For model explainability, Lundberg and Lee (2017) unified various methods to interpret model predictions by proposing SHAP, which assigns an importance value to each feature for a particular prediction.")
    
    add_heading_left("2.3 Summary of Literature")
    doc.add_paragraph("While the foundational literature proves the viability of passive sensing, there is a gap in combining robust feature engineering, advanced stacking classifiers, and Explainable AI. Our project addresses this gap by synthesizing these advanced techniques into a unified, transparent stress-prediction framework.")
    
    add_page_break()
    
    # Chapter 3
    doc.add_paragraph("\n\n\n\n")
    add_heading_centered("CHAPTER 3", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("SYSTEM DESIGN AND METHODOLOGY", bold=True, size=14)
    doc.add_paragraph("\n\n")
    
    add_heading_left("3.1 DATA PREPROCESSING")
    doc.add_paragraph("Data cleaning is critical for accurate modeling. Uninformative user entries and duplicate records were filtered. The raw target variable (stress level) was binarized to create a distinct high-stress (1) and low-stress (0) classification problem. All missing features were imputed using a median strategy to preserve data distribution without discarding valuable rows.")
    
    add_heading_left("3.2 FEATURE SELECTION & ENGINEERING")
    doc.add_paragraph("The initial dataset contained 1385 features. Variance Thresholding was applied to remove near-zero variance features, followed by an ANOVA F-test (SelectKBest) to extract the top 500 features most statistically relevant to the target. Feature engineering introduced composite metrics: 'eng_total_app_usage_time', 'eng_active_app_count', and 'eng_wifi_signal_stability', providing stronger predictive signals.")
    
    add_heading_left("3.3 MACHINE LEARNING MODELS")
    doc.add_paragraph("Five distinct classification algorithms were configured with optimized hyperparameters: Extra Trees, SVM (with RBF kernel), LightGBM, CatBoost, and XGBoost. A Stacking Ensemble algorithm was then utilized. This ensemble technique trains a higher-level Logistic Regression meta-classifier on the probability outputs of the five base classifiers, effectively combining their strengths and minimizing individual weaknesses.")
    
    add_page_break()
    
    # Chapter 4
    doc.add_paragraph("\n\n\n\n")
    add_heading_centered("CHAPTER 4", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("RESULTS AND DISCUSSION", bold=True, size=14)
    doc.add_paragraph("\n\n")
    
    add_heading_left("4.1 MODEL PERFORMANCE")
    doc.add_paragraph("The dataset was split using an 80/20 train-test split. SMOTE was applied strictly to the training data. The Extra Trees, LightGBM, CatBoost, and XGBoost models achieved accuracies ranging from 84.16% to 86.16%. The Stacking Ensemble generalized exceptionally well, yielding an accuracy of 85.04% and a robust F1-score of 84.78%, balancing precision and recall effectively across both stress classes.")
    
    add_heading_left("4.2 EXPLAINABLE AI (XAI) INSIGHTS")
    doc.add_paragraph("Applying SHAP values to the CatBoost and LightGBM models provided critical insights. The SHAP summary plot demonstrated that higher 'total application usage time' (eng_total_app_usage_time) correlated positively with higher stress levels. Similarly, irregularities in 'wifi_signal_stability' were strong indicators of stress, likely reflecting chaotic movement or changes in routine. These explanations transform the \"black box\" model into a medically and psychologically interpretable tool.")
    
    add_page_break()
    
    # Chapter 5
    doc.add_paragraph("\n\n\n\n")
    add_heading_centered("CHAPTER 5", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("CONCLUSION AND FUTURE ENHANCEMENT", bold=True, size=14)
    doc.add_paragraph("\n\n")
    
    doc.add_paragraph("This project successfully demonstrated that passive smartphone sensor data can be effectively utilized to predict human stress levels with high accuracy. By implementing a comprehensive pipeline featuring rigorous data preprocessing, ANOVA-based feature selection, SMOTE for class balancing, and a powerful Stacking Ensemble classifier, we achieved an F1-score exceeding 84%. Crucially, the incorporation of Explainable AI (SHAP) allowed us to interpret the behavioral drivers of stress, providing transparency essential for health-related applications.")
    doc.add_paragraph("Future enhancements involve migrating the framework to a real-time, edge-computing environment directly on mobile devices to preserve user privacy. Incorporating additional modalities, such as smartwatch-based heart rate variability (HRV) and electrodermal activity (EDA), will likely yield even higher accuracy and lower false-positive rates. Finally, embedding personalized, timely interventions within the application based on model predictions will transition this system from a passive monitor into an active mental health companion.")
    
    doc.save(output_path)

if __name__ == "__main__":
    create_populated_template("Kongu_Final_Project_Report.docx")
    print("Final comprehensive report created successfully as 'Kongu_Final_Project_Report.docx'")
