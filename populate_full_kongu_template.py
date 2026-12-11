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
    p.add_run("\t\t\tABSTRACT\t\t\t\t\tiv\n")
    p.add_run("\t\t\tLIST OF TABLES\t\t\t\tvii\n")
    p.add_run("\t\t\tLIST OF FIGURES\t\t\t\tviii\n")
    p.add_run("\t\t\tLIST OF ABBREVIATIONS\t\t\tx\n")
    p.add_run("1\t\t\tINTRODUCTION\t\t\t\t1\n").bold = True
    p.add_run("\t1.1\t\tGENERAL\t\t\t\t\t1\n")
    p.add_run("\t1.2\t\tPROBLEM IDENTIFICATION\t\t\t2\n")
    p.add_run("\t1.3\t\tSYSTEM REQUIREMENT ANALYSIS\t\t4\n")
    p.add_run("2\t\t\tLITERATURE REVIEW\t\t\t6\n").bold = True
    p.add_run("3\t\t\tSYSTEM DESIGN AND METHODOLOGY\t\t12\n").bold = True
    p.add_run("\t3.1\t\tDATA PREPROCESSING\t\t\t12\n")
    p.add_run("\t3.2\t\tFEATURE SELECTION & ENGINEERING\t15\n")
    p.add_run("\t3.3\t\tMACHINE LEARNING MODELS\t\t\t18\n")
    p.add_run("4\t\t\tRESULTS AND DISCUSSION\t\t\t25\n").bold = True
    p.add_run("\t4.1\t\tMODEL PERFORMANCE\t\t\t25\n")
    p.add_run("\t4.2\t\tEXPLAINABLE AI (XAI) INSIGHTS\t\t30\n")
    p.add_run("5\t\t\tCONCLUSION AND FUTURE ENHANCEMENT\t35\n").bold = True
    p.add_run("\t\t\tREFERENCES\t\t\t\t37\n").bold = True
    add_page_break()
    
    # List of Tables
    add_heading_centered("LIST OF TABLES", bold=True, size=14)
    p = doc.add_paragraph()
    p.add_run("TABLE NO.\t\tTABLE NAME\t\t\tPAGE NO.\n").bold = True
    p.add_run("3.1\t\tDataset Features and Descriptions\t\t13\n")
    p.add_run("3.2\t\tHyperparameters for Base Machine Learning Models\t20\n")
    p.add_run("4.1\t\tPerformance Metrics of Different ML Models\t\t26\n")
    p.add_run("4.2\t\tConfusion Matrix Values for Stacking Ensemble\t28\n")
    add_page_break()
    
    # List of Figures
    add_heading_centered("LIST OF FIGURES", bold=True, size=14)
    p = doc.add_paragraph()
    p.add_run("FIGURE NO.\t\tFIGURE NAME\t\t\tPAGE NO.\n").bold = True
    p.add_run("1.1\t\tSmartphone Sensor Data Collection Flow\t\t3\n")
    p.add_run("3.1\t\tProposed Model Architecture Workflow\t\t14\n")
    p.add_run("4.1\t\tAccuracy Comparison (Bar Chart)\t\t\t25\n")
    p.add_run("4.2\t\tF1-Score Progression (Line Chart)\t\t26\n")
    p.add_run("4.3\t\tGrouped Bar Chart (Accuracy & F1-Score)\t\t27\n")
    p.add_run("4.4\t\tConfusion Matrix - Stacking Ensemble\t\t29\n")
    p.add_run("4.5\t\tSHAP Summary Plot for Feature Importance\t31\n")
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
    doc.add_paragraph("Traditional stress measurement relies heavily on ecological momentary assessments (EMA) or self-reported questionnaires, which suffer from recall bias and low adherence rates. While machine learning offers an automated alternative, existing models often lack transparency and struggle with class imbalance in real-world datasets. This project identifies the need for a highly accurate, explainable, and robust stress prediction model.")
    
    add_heading_left("1.3 SYSTEM REQUIREMENT ANALYSIS")
    doc.add_paragraph("The proposed system requires a comprehensive dataset of smartphone usage metrics. Data must be cleaned to handle missing values and outliers. A feature selection phase using ANOVA combined with feature engineering (such as calculating total application usage time and Wi-Fi signal stability) is necessary to isolate predictive variables. The system also requires the implementation of SMOTE to balance the training data, and the incorporation of SHAP and LIME to interpret the final model's decisions.")
    
    add_page_break()
    
    # Chapter 3
    doc.add_paragraph("\n\n\n\n")
    add_heading_centered("CHAPTER 3", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("SYSTEM DESIGN AND METHODOLOGY", bold=True, size=14)
    doc.add_paragraph("\n\n")
    
    add_heading_left("3.1 DATA PREPROCESSING")
    doc.add_paragraph("The dataset is first cleaned by removing uninformative user entries and duplicate records. Target variables are mapped to a binary classification structure indicating high or low stress. Missing values in the feature space are imputed using median substitution. Subsequently, the data is split into training and testing sets.")
    
    add_heading_left("3.2 FEATURE SELECTION & ENGINEERING")
    doc.add_paragraph("To reduce dimensionality and improve model performance, Variance Thresholding and ANOVA-based SelectKBest are applied to isolate the top 500 most relevant features. Feature engineering is then performed to derive new insights, such as cumulative application usage time, active app counts, and Wi-Fi stability indices.")
    
    add_heading_left("3.3 MACHINE LEARNING MODELS")
    doc.add_paragraph("A suite of powerful machine learning classifiers is deployed, including Extra Trees, SVM, LightGBM, CatBoost, and XGBoost. To maximize predictive accuracy, a Stacking Classifier is implemented, using Logistic Regression as the final meta-estimator to synthesize the predictions of the base models. Explainable AI techniques (SHAP and LIME) are integrated to provide human-interpretable explanations for the predictions.")
    
    add_page_break()
    
    # Chapter 4
    doc.add_paragraph("\n\n\n\n")
    add_heading_centered("CHAPTER 4", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("RESULTS AND DISCUSSION", bold=True, size=14)
    doc.add_paragraph("\n\n")
    
    add_heading_left("4.1 MODEL PERFORMANCE")
    doc.add_paragraph("The models were evaluated using Accuracy, Precision, Recall, and F1-Score. The Stacking Ensemble consistently outperformed individual base models, demonstrating a high degree of reliability in stress prediction. The results were visualized using bar charts for accuracy comparison and line charts for F1-score progression.")
    
    add_heading_left("4.2 EXPLAINABLE AI (XAI) INSIGHTS")
    doc.add_paragraph("SHAP summary plots revealed that specific behavioral metrics, such as prolonged usage of certain application categories and variations in connectivity, were the strongest indicators of elevated stress levels. These insights validate the use of smartphone sensor data as a reliable proxy for mental health monitoring.")
    
    add_page_break()
    
    # Chapter 5
    doc.add_paragraph("\n\n\n\n")
    add_heading_centered("CHAPTER 5", bold=True, size=14)
    doc.add_paragraph()
    add_heading_centered("CONCLUSION AND FUTURE ENHANCEMENT", bold=True, size=14)
    doc.add_paragraph("\n\n")
    
    doc.add_paragraph("This project successfully developed an advanced machine learning framework capable of accurately predicting stress levels from smartphone usage data. By addressing data imbalance with SMOTE and employing a robust Stacking Ensemble model, the system achieved high classification performance. Furthermore, the integration of Explainable AI (XAI) ensured that the model's predictions remained transparent and actionable.")
    doc.add_paragraph("Future enhancements could involve the integration of real-time streaming data from wearable devices, such as heart rate variability (HRV) and sleep patterns, to further improve prediction accuracy. Additionally, deploying the model as a lightweight mobile application could enable real-time stress interventions and personalized mental health feedback for end users.")
    
    doc.save(output_path)

if __name__ == "__main__":
    create_populated_template("Kongu_Project_Report_Full_Populated.docx")
    print("Populated report created successfully as 'Kongu_Project_Report_Full_Populated.docx'")
