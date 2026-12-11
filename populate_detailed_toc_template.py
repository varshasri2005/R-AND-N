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
    p.add_run("\t\t1.2.1\tGeneral Context\t\t\t\t5\n")
    p.add_run("\t\t1.2.2\tExisting Systems\t\t\t\t12\n")
    p.add_run("\t\t\t1.2.2.1\tGeneral Overview\t\t\t19\n")
    p.add_run("\t\t\t1.2.2.2\tLimitations\t\t\t\t25\n")
    p.add_run("\t\t\t1.2.2.3\tProposed Solution\t\t\t29\n")
    p.add_run("\t\t1.2.3\tScope of the Project\t\t\t\t30\n")
    p.add_run("\t1.3\t\tSYSTEM REQUIREMENT ANALYSIS\t\t45\n")
    p.add_run("\t1.4\t\tORGANIZATION OF THE REPORT\t\t58\n")
    p.add_run("\n2.\t\t\tLITERATURE REVIEW\t\t\t69\n").bold = True
    p.add_run("\t2.1\t\tGENERAL\t\t\t\t\t75\n")
    p.add_run("\t2.2\t\tReview of Prior Models\t\t\t\t99\n")
    p.add_run("\t2.3\t\tSummary of Literature\t\t\t\t100\n")
    p.add_run("\n3.\t\t\tSYSTEM DESIGN AND METHODOLOGY\t\t102\n").bold = True
    p.add_run("\n4.\t\t\tRESULTS AND DISCUSSION\t\t\t115\n").bold = True
    p.add_run("\n5.\t\t\tCONCLUSION AND FUTURE ENHANCEMENT\t130\n").bold = True
    p.add_run("\n\t\t\tAPPENDICES\t\t\t\t133\n").bold = True
    p.add_run("\n\t\t\tREFERENCES\t\t\t\t135\n").bold = True
    p.add_run("\n\t\t\tMAPPING OF PROJECT GOALS TO SDG\t\t138\n").bold = True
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
    
    doc.save(output_path)

if __name__ == "__main__":
    create_populated_template("Kongu_Project_Report_Detailed_TOC.docx")
    print("Populated report created successfully as 'Kongu_Project_Report_Detailed_TOC.docx'")
