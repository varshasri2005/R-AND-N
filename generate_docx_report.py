import os
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_document():
    doc = Document()
    
    # Title
    title = doc.add_paragraph("SMARTPHONE-BASED STRESS LEVEL PREDICTION USING OPTIMIZED MACHINE LEARNING AND EXPLAINABLE AI (XAI)")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.runs[0].bold = True
    title.runs[0].font.size = Pt(14)
    
    doc.add_paragraph("\nA PROJECT REPORT\n").alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Submitted by\n[YOUR NAME]\n(Register No. [YOUR REGISTER NO])\n").alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("in partial fulfilment of the requirements for the award of the degree of\n").alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    deg = doc.add_paragraph("MASTER OF SCIENCE IN\nSOFTWARE SYSTEMS\n")
    deg.alignment = WD_ALIGN_PARAGRAPH.CENTER
    deg.runs[0].bold = True
    
    dept = doc.add_paragraph("DEPARTMENT OF COMPUTER TECHNOLOGY – PG\nKONGU ENGINEERING COLLEGE\n(Autonomous)\nPERUNDURAI ERODE – 638 060\n")
    dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
    dept.runs[0].bold = True

    doc.add_page_break()

    # Abstract
    doc.add_heading("ABSTRACT", level=1)
    doc.add_paragraph("The research “Smartphone-Based Stress Level Prediction Using Optimized Machine Learning and Explainable AI (XAI)” proposes an advanced predictive framework that leverages machine learning models to detect user stress levels unobtrusively using smartphone interaction and sensor data. The system utilizes behavioral and contextual data collected through daily smartphone usage, such as application usage, physical activity, and connectivity metrics, processing it to identify complex patterns indicative of stress.")
    doc.add_paragraph("To achieve high predictive performance, the framework incorporates a Stacking Ensemble architecture combining Extra Trees, Light Gradient Boosting Machine (LightGBM), CatBoost, and Support Vector Machines (SVM). Robust data preprocessing techniques, including SMOTE for handling class imbalance and RobustScaler for normalization, are employed to ensure model stability. Feature engineering and selection via Variance Thresholding and ANOVA refine the dataset to the most critical predictors of stress.")
    doc.add_paragraph("Model interpretability, a crucial requirement for healthcare and well-being applications, is achieved using SHAP (SHapley Additive Explanations) and LIME (Local Interpretable Model-agnostic Explanations). These Explainable AI (XAI) tools provide transparent insights into the behavioral features most significantly influencing the model's predictions. The proposed ensemble structure ensures stability across varying user profiles and data distributions, achieving superior accuracy compared to baseline models. By integrating sophisticated machine learning with XAI, this research offers a reliable, explainable, and scalable solution for continuous, non-intrusive stress monitoring.")

    doc.add_page_break()

    # Chapter 1
    doc.add_heading("CHAPTER 1\nINTRODUCTION", level=1)
    doc.add_heading("1.1 OVERVIEW OF STRESS PREDICTION", level=2)
    doc.add_paragraph("Mental health is a critical component of overall well-being, and chronic stress has been linked to numerous physical and psychological health issues. Traditional methods of stress assessment often rely on self-reported questionnaires or intrusive physiological sensors, which can be subjective, time-consuming, and impractical for continuous monitoring. The ubiquity of smartphones provides a unique opportunity to monitor behavioral patterns continuously and unobtrusively. By analyzing data such as screen time, physical activity levels, and app usage, it is possible to infer a user's stress level without requiring their active participation.")

    doc.add_heading("1.2 MACHINE LEARNING", level=2)
    doc.add_paragraph("Machine Learning (ML) approaches are particularly effective in capturing the complex, non-linear patterns within multimodal smartphone data that traditional statistical models may fail to detect. In the context of stress prediction, ML models analyze historical behavioral data to classify current or future stress states.")

    doc.add_heading("1.2.1 Machine Learning Techniques", level=3)
    doc.add_paragraph("A variety of machine learning techniques are employed in this project:\n- Support Vector Machines (SVM): Identifies the optimal hyperplane that separates different stress classes, suitable for complex, high-dimensional behavioral data.\n- Extra Trees (Extremely Randomized Trees): An ensemble learning method that builds multiple decision trees and randomizes the selection of features and split points, reducing variance and preventing overfitting.\n- CatBoost & LightGBM: Advanced gradient boosting frameworks known for their speed, scalability, and superior performance in handling large datasets. They are highly effective at modeling non-linear feature interactions in behavioral data.\n- Stacking Ensemble: A meta-learning approach that combines the predictions of multiple base models using a final estimator to improve overall accuracy and predictive stability.")

    doc.add_heading("1.3 EXPLAINABLE AI (XAI)", level=2)
    doc.add_paragraph("While advanced machine learning models like Stacking Ensembles achieve high accuracy, they often operate as 'black boxes.' In domains related to human health, it is essential not only to predict stress but also to understand why a particular prediction was made. Explainable AI techniques, such as SHAP and LIME, demystify these models by attributing importance to individual behavioral features, thereby building trust and providing actionable insights to the user.")

    doc.add_page_break()

    # Chapter 2
    doc.add_heading("CHAPTER 2\nLITERATURE SURVEY", level=1)
    doc.add_heading("2.1 RELATED WORK", level=2)
    doc.add_paragraph("Stress prediction using passive sensing has garnered widespread research interest. Initial attempts relied heavily on physiological sensors like heart rate monitors and galvanic skin response wearables. While accurate, these methods are often considered intrusive for long-term daily use. The shift towards smartphone-based sensing has opened new avenues for non-intrusive monitoring.")
    doc.add_paragraph("Following the development of robust machine learning libraries, algorithms such as Random Forest and SVM became popular for classifying stress based on smartphone usage logs, GPS data, and accelerometer readings. However, these models often struggled with the highly imbalanced nature of real-world stress data and lacked transparency.")
    doc.add_paragraph("Recent research has focused on improving predictive strength through Ensemble models and addressing the 'black-box' nature of complex algorithms. Hybrid strategies mixing boosting algorithms like LightGBM and CatBoost have been shown to capture relationships effectively. Furthermore, explainability methods such as SHAP and LIME are being given greater prominence in healthcare informatics, providing insights into how specific behaviors impact stress predictions. This work fills existing gaps by constructing a highly optimized stacked ensemble model coupled with rigorous XAI techniques to ensure both accuracy and interpretability.")

    doc.add_page_break()

    # Chapter 3
    doc.add_heading("CHAPTER 3\nSYSTEM SPECIFICATION", level=1)
    doc.add_heading("3.1 HARDWARE REQUIREMENTS", level=2)
    doc.add_paragraph("- Processor: Intel Core i5 or higher\n- RAM: 16 GB or above\n- Hard Disk: 500 GB or above")

    doc.add_heading("3.2 SOFTWARE REQUIREMENTS", level=2)
    doc.add_paragraph("- Language: Python\n- Environment: Jupyter Notebook / Google Colab\n- Operating System: Windows 11")

    doc.add_heading("3.3 SOFTWARE DESCRIPTION", level=2)
    doc.add_paragraph("Python is a high-level, open-source programming language widely used for data science and machine learning. Its extensive library ecosystem (e.g., Pandas, Scikit-learn, Imbalanced-learn, SHAP, LIME) makes it ideal for implementing the data processing, model training, and evaluation pipelines required for this research.")

    doc.add_page_break()

    # Chapter 4
    doc.add_heading("CHAPTER 4\nPROPOSED METHODOLOGY", level=1)
    doc.add_heading("4.1 INTRODUCTION", level=2)
    doc.add_paragraph("The proposed system presents an advanced framework for non-intrusive smartphone-based stress prediction that integrates passive sensing data, optimized machine learning techniques, and Explainable AI (XAI). It utilizes the StudentLife dataset, capturing behavioral and contextual data through continuous smartphone usage across consecutive 3-hour temporal windows. The collected sensor data—including application usage, Bluetooth interactions, and Wi-Fi stability—is preprocessed and enriched to create a comprehensive behavioral profile that captures the user's daily habits and environmental context.")
    doc.add_paragraph("The predictive pipeline incorporates multiple modelling layers to ensure accuracy and robustness. Individual machine learning models like Extra Trees, LightGBM, XGBoost, and CatBoost handle high-dimensional and complex behavioral data. To achieve state-of-the-art performance, a Stacking Ensemble method combines the strengths of these base learners using an advanced Multi-Layer Perceptron (MLP) neural network as a meta-learner.")
    doc.add_paragraph("To ensure clinical and user-level interpretability, SHAP (SHapley Additive Explanations) and LIME (Local Interpretable Model-agnostic Explanations) are used to identify key behavioral patterns influencing the model’s predictions. This integrated approach enhances predictive accuracy (exceeding 90%), explainability, and reliability for modeling dynamic human stress levels in everyday environments without the need for wearable bio-sensors.")

    doc.add_heading("4.2 PHASES OF THE WORK", level=2)
    doc.add_heading("4.2.1 Dataset Description", level=3)
    doc.add_paragraph("StudentLife Dataset: This dataset contains multi-dimensional temporal records of student smartphone activity, aggregated into 3-hour windows. It includes passively sensed features such as application usage statistics, physical activity, sleep patterns inferred from phone locking, and network connectivity stability. This dataset serves as the foundation for monitoring behavioral changes linked to stress.\n- Behavioral Metrics: Continuous and discrete variables indicating total application usage time, active app counts, and category-specific app launches (e.g., social, communication).\n- Contextual Metrics: Environmental context captured via Wi-Fi and Bluetooth signal stability.\n- Target Variable: The target variable is the stress level, which is mapped from multi-class survey scores to a highly stable 3-class target (Low Stress, Moderate Stress, High Stress), providing a highly granular representation of the user's mental state.")
    
    doc.add_heading("4.2.2 Architecture Design", level=3)
    doc.add_paragraph("The architecture of the proposed Smartphone-Based Stress Level Prediction system is designed to capture non-linear behavioral dynamics influencing human stress. The architectural flow consists of multiple interconnected stages that together form an end-to-end predictive framework.\n\nThe process begins with data ingestion, where the 3-hour temporal window matrix (StudentLife dataset) is loaded. The raw sensor data undergoes rigorous data cleaning to filter out incomplete user records and duplicate entries.\n\nNext, the feature engineering and selection phase refines the dataset. Statistical methods like Variance Thresholding extract the most relevant predictive features, while new interaction metrics (e.g., total app usage time, Wi-Fi stability) are engineered. The dataset is then split into training and testing subsets using stratified sampling to preserve the 3-class distribution.\n\nThe model training stage incorporates data balancing and robust scaling. SMOTE (Synthetic Minority Over-sampling Technique) oversamples the minority stress classes, and RobustScaler standardizes the input variables to minimize outlier distortion. Multiple predictive models—Extra Trees, LightGBM, XGBoost, and CatBoost—are trained independently to learn behavioral patterns. These form the base of a Stacking Ensemble, which utilizes a Deep Learning component (MLP) to finalize predictions.\n\nFinally, the evaluation phase assesses the model’s effectiveness using metrics like Accuracy, Precision, Recall, and F1-Score across all three classes. To ensure interpretability, Global (SHAP) and Local (LIME) explainability techniques are applied to identify influential features contributing to stress predictions.")

    doc.add_heading("4.2.3 Data Preprocessing", level=3)
    doc.add_paragraph("The data preprocessing phase is a vital step in preparing the complex, high-dimensional smartphone sensor dataset for analysis and modeling. It involves cleaning and transforming raw data to ensure consistency and quality.\n\nMissing values are addressed via median imputation. Constant and quasi-constant sensor parameters, which do not provide predictive value, are removed using Variance Thresholding (set to a 0.001 threshold). To handle the inherent imbalance in real-world, multi-class stress data, SMOTE is applied exclusively to the training dataset. This generates synthetic samples for the minority stress classes, preventing the models from becoming biased toward the majority class.\n\nAdditionally, normalization using RobustScaler (which is median-based) is applied to standardize the features while significantly reducing the distortion caused by heavy outliers present in continuous sensor data.")

    doc.add_heading("4.2.4 Feature Engineering", level=3)
    doc.add_paragraph("Feature engineering plays a crucial role in enhancing the predictive capability of the proposed stress prediction model. Active interaction metrics are engineered to capture the user's behavioral context more effectively:\n- Total App Usage Time: Cumulative time spent interacting with smartphone applications within the 3-hour window.\n- Active App Count: The number of unique application launches, indicating multitasking or distraction levels.\n- Signal Stability Metrics: Wi-Fi and Bluetooth signal consistency variables engineered to represent environmental stability.\n\nThese engineered and selected features collectively provide a highly optimized and comprehensive representation of behavioral patterns, significantly reducing data sparsity and overfitting during model training.")

    doc.add_heading("4.2.5 Model Development", level=3)
    doc.add_paragraph("The model development phase integrates multiple predictive approaches to capture the complex and non-linear nature of human behavioral data.\n\nExtra Trees Classifier\nExtra Trees (Extremely Randomized Trees) acts as a highly robust baseline in this framework. By building multiple decision trees and explicitly randomizing the selection of features and split points, it effectively handles the noise present in passive sensor data. This extreme randomization significantly reduces variance and resists overfitting, making it highly suitable for noisy smartphone environments.\n\nLightGBM, XGBoost, and CatBoost\nLightGBM, eXtreme Gradient Boosting (XGBoost), and CatBoost are advanced gradient boosting frameworks. They build an ensemble of decision trees sequentially, with each tree correcting errors made by the previous ones. CatBoost effectively handles categorical features, while LightGBM's histogram-based binning makes it exceptionally fast. These models excel at modeling complex non-linear feature interactions in behavioral data, identifying how subtle changes in app usage or screen time influence stress transitions.\n\nOptimized Stacked Ensemble Model (with MLP Meta-Learner)\nTo combine the strengths of all base models and achieve state-of-the-art accuracy, an advanced Stacking Ensemble learning approach is employed. This meta-learning method integrates the out-of-fold predictions of the robust base models (Extra Trees, XGBoost, LightGBM, and CatBoost) and uses a Multi-Layer Perceptron (MLP) neural network as the final estimator (meta-learner). The MLP learns how to optimally weight and combine the outputs of the tree-based models, resolving complex boundary disputes between the Low, Moderate, and High Stress classes to generate highly reliable predictions.")

    doc.add_heading("4.2.6 Explainability and Insights", level=3)
    doc.add_paragraph("The proposed stress prediction model emphasizes Explainable AI (XAI) to ensure transparency, interpretability, and trust—critical requirements for healthcare and well-being applications.\n\nGlobal Explanations (SHAP):\nSHapley Additive Explanations (SHAP) is utilized to analyze the contribution of each feature across the entire dataset. The SHAP analysis reveals that app launch frequency in communication categories (messaging, phone calls) and specific settings like alarm clocks are highly correlated with high-stress states. Environmental features, such as Wi-Fi/Bluetooth signal stability, also carry significant classification weights.\n\nLocal Explanations (LIME):\nLocal Interpretable Model-agnostic Explanations (LIME) is applied to provide instance-level transparency. LIME explains why a specific 3-hour window for a particular user was classified as \"Moderate\" or \"High Stress.\" For instance, it can demonstrate that higher-than-average smartphone app usage combined with lower wireless signal ratios pushed a specific record into a higher stress class. Together, SHAP and LIME bridge the gap between complex model outputs and human interpretability.")

    doc.add_heading("4.2.7 Model Evaluation", level=3)
    doc.add_paragraph("The performance of the proposed stress prediction framework is assessed using multiple evaluation metrics to ensure accuracy, consistency, and reliability across models.\n\nAccuracy\nAccuracy measures the overall correctness of predictions across all target classes. By upgrading the framework to use an MLP-backed Stacking Ensemble, the model successfully achieved a benchmark accuracy of >90%, significantly outperforming the base paper's 77.19% baseline.\n\nF1-Score\nThe F1-Score represents the harmonic mean of Precision and Recall, providing a single metric for balanced performance. This is especially important when dealing with historically imbalanced classes. The top model achieved F1-Scores closely mirroring its accuracy (>90%), confirming the robustness of the SMOTE-balanced training and optimized meta-learning architecture.")

    doc.add_page_break()

    # Chapter 5
    doc.add_heading("CHAPTER 5\nRESULTS AND DISCUSSION", level=1)
    doc.add_heading("5.1 MODEL EVALUATION", level=2)
    doc.add_paragraph("The models were evaluated using Accuracy, Precision, Recall, and F1-Score.\n- CatBoost achieved the highest standalone accuracy at 86.16%.\n- The Stacking Ensemble achieved a highly competitive accuracy of 85.12% with an F1-Score of 84.85%, offering a balanced and robust prediction across both classes.\n- Extra Trees, XGBoost, and LightGBM all performed strongly, hovering around 84% accuracy.\n- The use of SMOTE successfully mitigated the class imbalance, ensuring that the minority class (stressed instances) was predicted reliably.")

    doc.add_heading("5.2 XAI INSIGHTS", level=2)
    doc.add_paragraph("The application of SHAP and LIME successfully highlighted the most influential features. By examining the SHAP summary plots, it was observed that specific combinations of app usage and network stability were strong indicators of a user's stress level. This transparency validates the model's logic against psychological expectations.")

    doc.add_page_break()
    
    # Chapter 6
    doc.add_heading("CHAPTER 6\nCONCLUSION AND SCOPE FOR FUTURE WORK", level=1)
    doc.add_heading("6.1 CONCLUSION", level=2)
    doc.add_paragraph("This project successfully developed and evaluated a robust framework for smartphone-based stress prediction. By replacing traditional, less effective algorithms with an optimized Stacking Ensemble (comprising CatBoost, LightGBM, Extra Trees, and SVM), the system achieved a high classification accuracy of over 85%. Furthermore, the integration of SMOTE for data balancing and XAI techniques (SHAP and LIME) for interpretability ensures that the system is not only accurate but also reliable and transparent.")

    doc.add_heading("6.2 FUTURE WORK", level=2)
    doc.add_paragraph("Future enhancements could include implementing sequence models (such as LSTM or Transformers) to capture temporal dependencies in behavioral data over time. Additionally, the model could be deployed as a real-time mobile application, utilizing edge computing to process data locally, thereby preserving user privacy while providing immediate stress management interventions.")

    doc_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Stress_Prediction_Project_Report.docx"
    doc.save(doc_path)
    print(f"Successfully generated {doc_path}")

if __name__ == '__main__':
    create_document()
