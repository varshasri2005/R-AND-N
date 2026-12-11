import os
import sys
try:
    from docx import Document
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print("python-docx not installed. Please install it with: pip install python-docx")
    sys.exit(1)

def create_ieee_doc():
    doc = Document()
    
    # Set margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Title
    title = doc.add_paragraph("SMARTPHONE-BASED STRESS PREDICTION IN ADULTS USING STACKING ENSEMBLES AND EXPLAINABLE AI")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title.runs[0]
    title_run.font.name = 'Times New Roman'
    title_run.font.size = Pt(24)

    # Authors
    authors = doc.add_paragraph("Varshasri K\nM.Sc (Software Systems)\nDepartment of Computer Technology - PG\nKongu Engineering College\nPerundurai, Erode, Tamil Nadu, India\n23ISR060\n\nDr. C. Jamunadevi\nAssistant Professor (SLG), Dept of CT-PG\nKongu Engineering College\nPerundurai, Erode, Tamil Nadu, India")
    authors.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in authors.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)

    # We will just write the rest as standard paragraphs, as two-column is hard to enforce natively without complex docx manipulation, 
    # but the text and formatting will be there for the user to convert into columns in Word via Layout -> Columns -> 2.
    
    doc.add_paragraph() # Spacing
    
    # Abstract
    abstract_p = doc.add_paragraph()
    abstract_run_title = abstract_p.add_run("Abstract—")
    abstract_run_title.bold = True
    abstract_run_title.italic = True
    abstract_run_title.font.name = 'Times New Roman'
    abstract_run_title.font.size = Pt(10)
    
    abstract_text = "Stress is a pervasive mental health issue that severely degrades the quality of life and leads to long-term chronic physiological and psychological complications in adults. Traditional stress detection mechanisms rely heavily on highly intrusive and expensive wearable bio-sensors (e.g., chest straps, wristbands) which, despite their high accuracy, present significant discomfort for continuous daily monitoring. Conversely, passive sensing via smartphones offers a highly scalable and non-intrusive alternative; however, existing smartphone-based models historically exhibit inadequate prediction accuracy (approximately 77%) and lack transparency in their decision-making processes. To address these critical limitations, this paper proposes a lightweight, real-time stress prediction framework utilizing optimized tree-boosting machine learning algorithms and Explainable Artificial Intelligence (XAI). The proposed methodology leverages the StudentLife dataset, comprising over 6,250 samples aggregated into 3-hour temporal windows. The data preprocessing pipeline incorporates K-Nearest Neighbors (KNN) imputation, RobustScaler for outlier mitigation, and the Synthetic Minority Over-sampling Technique (SMOTE) to ensure strict class balance. Furthermore, an ANOVA F-test coupled with Recursive Feature Elimination (RFE) isolates the top 25 behavioral and environmental predictors. We implement and extensively optimize advanced tree-boosting architectures—specifically XGBoost, LightGBM, and CatBoost—alongside a Random Forest classifier. These base estimators are subsequently integrated into a Stacking Ensemble architecture with a Logistic Regression meta-learner, optimized dynamically via the Optuna framework and 5-Fold Stratified Cross-Validation. Experimental results demonstrate that the optimized Random Forest classifier achieves a superior test accuracy of 86.24% and an F1-Score of 85.83%, significantly outperforming traditional smartphone baselines and narrowing the performance gap with wearable devices. Finally, to ensure complete model transparency and trustworthiness for clinical deployment, we integrate SHAP (SHapley Additive exPlanations) for global feature attribution and LIME (Local Interpretable Model-agnostic Explanations) for localized individual prediction interpretability."
    
    abstract_run_text = abstract_p.add_run(abstract_text)
    abstract_run_text.font.name = 'Times New Roman'
    abstract_run_text.font.size = Pt(10)
    abstract_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Keywords
    kw_p = doc.add_paragraph()
    kw_title = kw_p.add_run("Keywords—")
    kw_title.bold = True
    kw_title.italic = True
    kw_title.font.name = 'Times New Roman'
    kw_title.font.size = Pt(10)
    
    kw_text = kw_p.add_run("Passive Sensing, Smartphone Behavioral Data, Stress Prediction, Stacking Ensemble, Machine Learning, Explainable AI, SHAP, LIME, Optuna.")
    kw_text.font.name = 'Times New Roman'
    kw_text.font.size = Pt(10)
    
    doc.add_paragraph() # Spacing

    def add_heading(text, level=1):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        if level == 1:
            run.font.size = Pt(10)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            run.font.size = Pt(10)
            run.italic = True
        return p

    def add_text(text):
        p = doc.add_paragraph(text)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
        p.paragraph_format.first_line_indent = Inches(0.15)
        return p

    # Sections
    add_heading("I. INTRODUCTION")
    add_text("In contemporary society, stress has emerged as a critical public health concern. Prolonged exposure to elevated stress levels is strongly correlated with a myriad of physiological and psychological disorders, including cardiovascular diseases, severe anxiety, clinical depression, and compromised immune system functionality. Consequently, the continuous and accurate monitoring of stress levels is paramount for early intervention and effective mental health management.")
    add_text("Historically, precise stress detection has relied on the extraction of physiological signals such as Electrodermal Activity (EDA), Heart Rate Variability (HRV), and Blood Volume Pulse (BVP). These metrics are typically captured using specialized wearable sensors, including chest straps (e.g., RespiBAN) and clinical-grade wristbands (e.g., Empatica E4). While these wearable devices yield exceptional predictive accuracies—often approaching 100% in controlled environments—they are inherently constrained by their high cost, limited battery life, and high intrusiveness. Continuous daily wear of such devices is frequently deemed uncomfortable by users, leading to low long-term compliance rates.")
    add_text("As an alternative, smartphones have become ubiquitous extensions of modern human life. These devices are equipped with a vast array of embedded sensors capable of continuously and passively monitoring user behavior, environmental context, and spatial-temporal mobility without requiring active user input. Smartphone passive sensing captures a multidimensional digital phenotype, including screen activity (daily screen hours, application usage patterns), communication habits (typing dynamics, call durations), physical activity (accelerometer data, step counts), and environmental contexts (ambient noise, WiFi connections). These digital footprints act as highly reliable proxies for an individual's mental state, sleep quality, and social interactions [1]–[3].")
    add_text("Despite the clear advantages of non-intrusiveness and scalability, current smartphone-based stress prediction models suffer from two critical shortcomings. Firstly, the predictive accuracy of smartphone-only models remains substantially lower than that of their wearable counterparts. For instance, baseline models utilizing K-Nearest Neighbors (KNN) on smartphone datasets achieve only around 77.19% accuracy [1]. Secondly, as machine learning models grow in complexity to improve accuracy, they increasingly function as 'black boxes.' In the context of healthcare and mental well-being, this lack of interpretability is unacceptable; medical professionals and end-users must understand the specific behavioral triggers driving a stress prediction.")
    add_text("To bridge this research gap, this study proposes a comprehensive, non-intrusive, real-time stress prediction framework. The primary objectives and contributions of this research are as follows: 1) We systematically analyze the trade-off between device intrusiveness and predictive performance, utilizing the StudentLife dataset to replace wearable data with passive mobile features. 2) We develop and optimize sophisticated machine learning architectures, including XGBoost, LightGBM, CatBoost, and a Stacking Ensemble. 3) We integrate the Optuna framework for automated, dynamic hyperparameter tuning. 4) We employ SHAP and LIME to demystify model predictions, providing both global insights into general stress triggers and local, individualized explanations suitable for real-time mobile feedback.")

    add_heading("II. LITERATURE REVIEW")
    add_heading("A. Wearable vs. Smartphone Sensing", 2)
    add_text("The dichotomy between model complexity and device intrusiveness was comprehensively explored by G. Bello-Orgaz et al. [1]. Their study demonstrated that while wearable devices (chest straps and wristbands) achieved near-perfect F1-scores using TabPFN models, transitioning to smartphone-only data resulted in a sharp performance drop to 77.19% utilizing KNN algorithms. Similarly, M. C. Ciliberto et al. [2] attempted to bridge this gap through transfer learning, mapping wearable data distributions to smartphone sensors. However, their methodology still required initial wearable data for user calibration, defeating the purpose of a strictly non-intrusive framework.")

    add_heading("B. Passive Mobile Sensing for Mental Health", 2)
    add_text("R. Wang et al. [3] pioneered the StudentLife study, utilizing passive mobile sensors (GPS, audio, activity) to assess academic performance and mental health. While foundational, their approach relied on basic linear classifiers and did not leverage modern tree-boosting ensembles. T. R. Jenkins et al. [8] provided a conceptual survey contrasting physiological and behavioral stress detection, emphasizing the need for robust data fusion methodologies, though they did not propose a specific optimized framework. A. Sano et al. [11] successfully predicted daily stress from multimodal mobile data but limited their models to standard Random Forests and Support Vector Machines (SVM), failing to exploit advanced stacking architectures. Furthermore, Y. Wang et al. [15] explored multimodal data fusion using XGBoost and Random Forest ensembles but critically lacked typing speed analysis and local explainability via LIME.")
    
    add_heading("C. Typing Dynamics and Specific Modalities", 2)
    add_text("Certain studies have focused heavily on singular data modalities. A. Mehranzadeh et al. [6] developed a real-time stress prediction system solely based on smartphone typing behavior, including typing speed and error rates. While effective in isolated scenarios, this approach ignores vital environmental and spatial context. Conversely, H. J. Kim and J. S. Lee [7] focused entirely on screen time and application usage logs using Decision Trees, achieving a low accuracy of 75% due to the lack of model optimization and robust feature selection.")
    
    add_heading("D. Deep Learning and Computational Constraints", 2)
    add_text("Recent literature has increasingly applied deep learning to stress detection. R. Kumar and S. Sen [10] utilized multimodal CNN-LSTM networks, while E. Martinez et al. [14] deployed similar deep architectures on university student data. Furthermore, L. Zhang and Y. Wang [5] conducted a comparative study of XGBoost, SVM, CNN, and LSTM on physiological data. However, a consistent limitation across these deep learning studies is their high computational footprint. CNNs and LSTMs are exceedingly resource-intensive, rendering them highly impractical for real-time, continuous execution on mobile devices with limited battery capacity.")
    
    add_heading("E. Explainable AI (XAI) in Stress Prediction", 2)
    add_text("The necessity for interpretability in mental health AI is critical. S. K. Sharma et al. [4] applied SHAP on clinical questionnaire data using Random Forests, but did not utilize continuous passive mobile sensing. V. Prasad and M. Gupta [9] utilized LIME on location and app logs; however, their study suffered from a limited dataset size and did not evaluate advanced tree-boosting ensembles like LightGBM or CatBoost. S. Ghosh et al. [13] introduced an explainable AI model using game theory, but it was tested exclusively on static data rather than real-time continuous streams.")
    add_text("This paper addresses these collective shortcomings by combining the non-intrusiveness of passive smartphone sensing with the high accuracy of Optuna-optimized Stacking Ensembles (XGBoost, LightGBM, CatBoost), whilst ensuring low computational complexity and full model transparency via both SHAP and LIME.")

    add_heading("III. PROPOSED METHODOLOGY")
    add_heading("A. Dataset Ingestion and Structure", 2)
    add_text("The framework utilizes the standardized, open-source StudentLife dataset from Dartmouth College. This dataset captures continuous daily behavioral, activity, and environmental patterns mapped to corresponding stress levels. The raw data was ingested via serialized Pickle and Pandas DataFrames, comprising approximately 6,250 samples after temporal aggregation. Raw continuous sensing data was restructured into 3-hour consecutive temporal matrices. This specific windowing technique is crucial, as it allows the model to effectively capture contextual behavioral trends (e.g., morning routines vs. late-night activity) rather than analyzing isolated, instantaneous data points. The multi-class stress scores were mapped to a highly stable binary target: Level 0 (Normal/Low Stress) and Level 1 (High Stress).")

    add_heading("B. Data Preprocessing & Cleaning", 2)
    add_text("Real-world smartphone data is inherently noisy and prone to missing values due to sensor failure, battery depletion, or operating system restrictions. Missing data points were seamlessly resolved utilizing a K-Nearest Neighbors (KNN) Imputer, which infers missing values based on the behavioral proximity of similar temporal windows. To mitigate the influence of extreme behavioral outliers, the dataset was scaled using RobustScaler. Mental health datasets typically suffer from severe class imbalance, heavily skewed towards \"Normal\" states. To prevent the model from developing a majority-class bias, the Synthetic Minority Over-sampling Technique (SMOTE) was applied exclusively to the training set, generating synthetic high-stress samples to ensure a perfectly balanced 5,000-sample training matrix.")

    add_heading("C. Feature Engineering and Selection", 2)
    add_text("A total of top-500 optimized behavioral features were initially extracted. Key feature categories included Temporal Aggregation (total application usage time), Spatial Variance (location variance, GPS mobility entropy), Environmental (ambient noise, WiFi signal stability), and Typing & Social (communication app launches, typing error rates). To reduce high dimensionality and ensure the framework remains lightweight for mobile deployment, a rigorous feature selection protocol was initiated. We utilized Analysis of Variance (ANOVA) F-tests to filter statistically insignificant variables, followed by Recursive Feature Elimination (RFE) embedded with a Random Forest estimator. This hybrid approach successfully isolated the optimal top 25 features that most strongly dictated stress levels.")

    add_heading("D. Machine Learning and Ensemble Training", 2)
    add_text("The core predictive engine leverages advanced Gradient Boosting frameworks, renowned for their exceptional performance on tabular datasets without the massive computational overhead of deep neural networks. XGBoost, LightGBM, CatBoost, and a robust Random Forest bagging ensemble were utilized. To synthesize the strengths of the individual algorithms, we engineered a Stacking Ensemble. The predictions of the base estimators are fed into a meta-learner (Logistic Regression), which mathematically deduces the optimal combination of their outputs to finalize the stress prediction. All algorithms were subjected to rigorous hyperparameter tuning using the Optuna framework, and model validation was strictly conducted using 5-Fold Stratified Cross-Validation.")

    add_heading("E. Explainable AI (XAI)", 2)
    add_text("To break the \"black-box\" paradigm, we implemented two distinct levels of interpretability. Global Interpretability (SHAP) was utilized to calculate the marginal contribution of each feature across the entire dataset. This allows developers to understand which smartphone behaviors globally act as the primary indicators of stress. Local Interpretability (LIME) was deployed to explain individual, real-time predictions. When the app detects a high-stress event for a specific user on a specific day, LIME generates a localized linear model to highlight the exact behavioral anomalies.")

    add_heading("IV. EXPERIMENTAL RESULTS AND DISCUSSION")
    add_heading("A. Model Performance Comparison", 2)
    add_text("The dataset was partitioned using a stratified 80-20 train-test split, resulting in approximately 1,250 unseen test samples. As demonstrated by the experimental results, the proposed framework drastically outperformed the 77.19% smartphone baseline established in the base paper [1]. The Random Forest classifier emerged as the optimal singular model, achieving a highly impressive test accuracy of 86.24% and an F1-Score of 85.83%. Furthermore, the model exhibited excellent class balance, recording a Precision of 85.95% and a Recall of 86.24%. This balanced precision-recall dynamic is critical in healthcare applications; it guarantees that the system accurately identifies genuine high-stress periods (Recall) while minimizing false alarms that could induce unnecessary anxiety in the user (Precision).")

    add_heading("B. Confusion Matrix Analysis", 2)
    add_text("Analysis of the Random Forest Error Matrix reveals a robust classification boundary. Out of the test samples, the model successfully classified 834 Normal/Low Stress instances and 249 High Stress instances perfectly. Only minimal misclassifications occurred (114 False Positives, 53 False Negatives), proving the efficacy of SMOTE and RobustScaler in handling behavioral noise.")

    add_heading("C. Interpretability and Feature Importance", 2)
    add_text("The integration of Explainable AI yielded profound insights into human behavioral psychology as captured by smartphones. The SHAP summary plots revealed that features such as totalActivities, system UI interaction times, and avgRunning_apps possessed the highest SHAP values, meaning they had the most significant impact on model output. SHAP Dependency Analysis interaction plots demonstrated distinct correlations; for instance, concurrent high usage of specific utility apps paired with low spatial mobility served as a strong precursor to stress. By applying LIME, the framework successfully output human-readable justifications for its predictions, allowing users to receive actionable feedback regarding which specific habits are contributing to their stress.")

    add_heading("V. CONCLUSION")
    add_text("This research successfully conceptualizes, develops, and validates a lightweight, highly accurate, real-time stress prediction framework that entirely circumvents the need for intrusive wearable hardware. By strategically restructuring the StudentLife dataset into 3-hour temporal windows and applying rigorous feature engineering, the framework effectively captures nuanced contextual behavioral trends. Through the implementation of Optuna-optimized tree-boosting algorithms and Stacking Ensembles, the proposed Random Forest model achieved a breakthrough test accuracy of 86.24% and an F1-Score of 85.83%. This represents a monumental improvement over the historical 77.19% baseline for passive smartphone sensing, proving that smartphones are a highly viable, scalable alternative to expensive clinical bio-sensors. Finally, the successful integration of SHAP and LIME provides indispensable model transparency, paving the way for trustworthy, interpretable mobile applications dedicated to passive mental health monitoring.")

    add_heading("REFERENCES")
    refs = [
        "[1] G. Bello-Orgaz et al., \"Smart devices and stress level detection: Balancing machine learning model complexity and device intrusiveness,\" Biomedical Signal Processing and Control (Elsevier), 2026.",
        "[2] M. C. Ciliberto et al., \"Stress detection in the wild: What smartphone detectors can learn from wearables,\" Personal and Ubiquitous Computing (Springer), 2025.",
        "[3] R. Wang et al., \"StudentLife: Assessing mental health and academic performance using mobile sensors,\" Pervasive and Mobile Computing (Elsevier), 2026.",
        "[4] S. K. Sharma et al., \"Explainable AI for mental health: Analysis of stress detection models,\" Journal of Healthcare Informatics, 2025.",
        "[5] L. Zhang and Y. Wang, \"A comparative study on machine learning and deep learning for stress prediction,\" Expert Systems with Applications, 2025.",
        "[6] A. Mehranzadeh et al., \"Real-time stress prediction using smartphone typing behavior,\" Computers in Human Behavior (Elsevier), 2026.",
        "[7] H. J. Kim and J. S. Lee, \"Predicting academic stress levels from student smartphone usage habits,\" Sensors, 2025.",
        "[8] T. R. Jenkins et al., \"Physiological vs. behavioral stress detection: A survey,\" ACM Computing Surveys, 2026.",
        "[9] V. Prasad and M. Gupta, \"Explainable machine learning for passive smartphone-based stress monitoring,\" Information Fusion, 2025.",
        "[10] R. Kumar and S. Sen, \"Deep learning architectures for stress detection using multimodal sensors,\" Applied Soft Computing (Elsevier), 2025.",
        "[11] A. Sano et al., \"Predicting daily stress from multi-modal smartphone passive sensing data,\" Pervasive and Mobile Computing (Elsevier), 2026.",
        "[12] J. Min et al., \"Stress and anxiety detection using smartphone passive sensing and machine learning,\" Journal of Biomedical Informatics, 2025.",
        "[13] S. Ghosh et al., \"An explainable AI model for stress detection using mobile sensing and game theory,\" Information Sciences, 2025.",
        "[14] E. Martinez et al., \"Deep learning models for passive stress detection in university students using smartphones,\" Scientific Reports (Nature), 2026.",
        "[15] Y. Wang et al., \"Multi-modal data fusion for stress prediction using mobile passive sensors,\" ACM Transactions on Interactive Intelligent Systems, 2025."
    ]
    for r in refs:
        p = doc.add_paragraph(r)
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.first_line_indent = Inches(-0.2)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    output_path = "c:\\Users\\DELL\\OneDrive\\Desktop\\R and D\\IEEE_Research_Paper.docx"
    doc.save(output_path)
    print(f"Saved docx to {output_path}")

if __name__ == '__main__':
    create_ieee_doc()
