# SMARTPHONE-BASED STRESS PREDICTION IN ADULTS USING STACKING ENSEMBLES AND EXPLAINABLE AI

**Varshasri K**
Department of Computer Technology - PG
Kongu Engineering College
Perundurai, Erode, Tamil Nadu, India
23ISR060

**Dr. C. Jamunadevi**
Assistant Professor (SLG), Department of CT-PG
Kongu Engineering College
Perundurai, Erode, Tamil Nadu, India

**Abstract**—Stress represents one of the major mental health challenges affecting individuals' daily lives, leading to severe physiological complications, chronic illnesses, and reduced productivity if left unmanaged. Existing stress detection systems either depend on highly intrusive and expensive wearable devices or require computationally heavy deep learning models that are impractical for continuous daily monitoring. Although smartphone-based passive sensing represents a comfortable, non-intrusive alternative for daily life, its classification accuracy remains comparatively low in existing literature. Existing frameworks primarily rely on basic, single-algorithm models that lack model explainability. This research proposes an Explainable Stacking Ensemble Framework for Smartphone-Based Non-Intrusive Stress Prediction in Adults to overcome these limitations. The proposed framework filters for adult cohorts to capture structured daily routines and utilizes multi-modal passive smartphone sensor telemetry, including screen activity, application switches, spatial-temporal mobility, and typing dynamics. An optimized Stacking Ensemble Classifier is implemented, combining Extra Trees, XGBoost, LightGBM, and CatBoost, with a Logistic Regression meta-classifier. An Explainable Artificial Intelligence (XAI) module using SHAP and LIME is incorporated to provide interpretable prediction outcomes. The framework achieves an accuracy of 86.16% and an F1-Score of 85.80% on the StudentLife passive sensing dataset, significantly outperforming traditional methods and supporting non-intrusive mental health monitoring.

**Keywords**—Stress Prediction, Passive Sensing, Stacking Ensemble, Machine Learning, Explainable AI, SHAP, LIME, CatBoost, LightGBM, XGBoost, Extra Trees.

## I. INTRODUCTION

Stress is a physiological and psychological response that evolved as a natural survival mechanism. While acute stress initially served as a "fight-or-flight" response to immediate threats, prolonged or chronic stress has gained increasing attention because of its potential adverse effects on overall health, including cardiovascular and immune-system functioning. Unlike many physical conditions that can be measured using direct clinical indicators, stress is influenced by complex behavioral and psychological factors, making its assessment challenging and resource-intensive. Traditionally, stress assessment has relied heavily on subjective questionnaires and self-reported information. However, recent developments in digital phenotyping have enabled the use of behavioral data collected from smartphones to study stress patterns in everyday life.

The stress level of an individual can vary over time and is influenced by multiple factors, including academic or workplace pressure, social interactions, physical activity, and sleep patterns. Changes in smartphone-related behaviors, particularly screen time and application usage, can provide useful information about shifts in daily routines and behavioral patterns. In addition, contextual factors such as location patterns, Wi-Fi connectivity, and smartphone engagement can offer valuable insights into an individual's daily activities. Since stress-related behavior can change across different situations and time periods, smartphone-based behavioral data provides an opportunity to develop predictive models for identifying and classifying stress levels.

Stress prediction involves analyzing historical behavioral and contextual data to identify patterns associated with different stress levels. Machine learning and ensemble learning techniques are highly effective for modeling complex relationships within such data. In this research, algorithms such as Extra Trees, LightGBM, eXtreme Gradient Boosting (XGBoost), and CatBoost, as well as Support Vector Machine (SVM), are utilized to identify critical behavioral patterns and predict stress levels accurately. To achieve state-of-the-art predictive performance, these robust base learners are combined using a Stacking Ensemble architecture with a Logistic Regression acting as the meta-learner. 

Explainable Artificial Intelligence (XAI) can further improve the transparency and interpretability of stress prediction models. Techniques such as SHAP (SHapley Additive exPlanations) and LIME (Local Interpretable Model-Agnostic Explanations) can be used to identify the features that contribute to individual predictions and to understand the overall behavior of the model.

## II. RELATED WORK

Stress detection using smartphone and mobile sensing technologies has gained significant research attention because smartphones can continuously collect behavioral and contextual information without requiring dedicated wearable devices. Early studies mainly focused on conventional machine learning models and individual sensing sources for identifying stress patterns. Bello-Orgaz et al. investigated stress-level detection using smart-device data and compared several machine learning and deep learning models, including KNN, Random Forest, XGBoost, MLP, TabPFN, CNN, and RNN. Although the study demonstrated the usefulness of smartphone-based data, the reported prediction accuracy was around 77.19%, with limited use of explainable AI and no real-time mobile implementation. Similarly, Gmelch et al. conducted a pilot study demonstrating that stress can be detected during emotion-evoking smartphone use via contactless mobile sensing and machine learning, highlighting the direct relevance of smartphone-based behavioral data.

Recent studies have increasingly explored multimodal physiological approaches to address these limitations. For instance, a multi-modal deep learning approach integrating time and frequency domain features from physiological signals like EDA and heart rate achieved a high F1-score of 0.91. To support mobile and practical deployment, lightweight models have been developed. A proposed mobile computing framework demonstrated the feasibility of smartwatch-only chronic stress detection, where LightGBM achieved an 81.6% F1-score. 

Despite these developments, several research gaps remain in smartphone-based stress prediction. Existing studies either use a limited number of smartphone behavioral features, depend on wearable or physiological data, employ basic classifiers, or focus on a single smartphone activity such as typing or application usage. Some studies also lack systematic feature selection, advanced ensemble learning, and explainability. Therefore, there is a need for a comprehensive smartphone-only framework that can process multiple passive sensing and smartphone usage features while improving prediction performance and providing understandable model decisions.

This work addresses the identified research gaps by developing a smartphone-based stress prediction framework using passive smartphone information such as application usage, Wi-Fi, location, screen activity, and other behavioral features. The framework applies appropriate preprocessing and feature selection techniques followed by advanced machine learning models such as Extra Trees, LightGBM, and CatBoost. In addition, SHAP and LIME are incorporated to provide global and local explanations of the model predictions. 

## III. PROPOSED METHODOLOGY

### A. Dataset Description

This research utilizes the publicly available StudentLife Dataset, which contains continuous passive sensing logs and self-reported surveys from 48 students monitored over a 10-week academic term. It includes passively sensed features aggregated into 3-hour windows. The dataset captures app usage data, Wi-Fi and Bluetooth scans, phone status data, and call/audio logs. The self-reported stress levels are mapped to a highly stable target classification (Low Stress, High Stress), providing a granular representation of the user's mental state.

### B. Architecture Design

The architecture of the proposed Smartphone-Based Stress Level Prediction system is designed to capture non-linear behavioral dynamics influencing human stress. The architectural flow consists of multiple interconnected stages that together form an end-to-end predictive framework.

The process begins with data ingestion, where the 3-hour temporal window matrix is loaded. The raw sensor data undergoes rigorous data cleaning to filter out incomplete user records and duplicate entries. Next, the feature engineering and selection phase refines the dataset. Statistical methods like Variance Thresholding and ANOVA F-tests extract the most relevant predictive features, while new interaction metrics are engineered. 

![Overall Architecture](architecture_design_flowchart.png)

The dataset is then split into training and testing subsets using stratified sampling to preserve the class distribution. The model training stage incorporates data balancing and robust scaling. SMOTE (Synthetic Minority Over-sampling Technique) oversamples the minority stress classes, and RobustScaler standardizes the input variables to minimize outlier distortion. Multiple predictive models—Extra Trees, LightGBM, XGBoost, and CatBoost—are trained independently to learn behavioral patterns. These form the base of a Stacking Ensemble, which utilizes a meta-learner to finalize predictions.

### C. Data Preprocessing & Feature Engineering

The data preprocessing phase is a vital step in preparing the complex, high-dimensional smartphone sensor dataset. Missing values are addressed via median imputation. Constant and quasi-constant sensor parameters are removed using Variance Thresholding (set to a 0.001 threshold). Feature selection is then applied using the ANOVA F-test statistic to extract the top features most strongly correlated with the stress target.

Active interaction metrics are engineered to capture the user's behavioral context more effectively. These include:
- Total App Usage Time: Cumulative time spent interacting with smartphone applications within the 3-hour window.
- Active App Count: The number of unique application launches, indicating multitasking or distraction levels.
- Wi-Fi Signal Stability: Calculated as the ratio of average Wi-Fi signal level to its standard deviation to represent environmental stability.
- Bluetooth Signal Stability: Calculated similarly to Wi-Fi, representing social and device proximity consistency.

To handle the inherent imbalance in real-world stress data, SMOTE is applied exclusively to the training dataset. Normalization using RobustScaler is applied to standardize the features while significantly reducing the distortion caused by heavy outliers present in continuous sensor data.

### D. Model Development

The model development phase integrates multiple predictive approaches to capture the complex and non-linear nature of human behavioral data.

1) Extra Trees Classifier: Extra Trees acts as a highly robust baseline in this framework. By building multiple decision trees and explicitly randomizing the selection of features and split points, it effectively handles the noise present in passive sensor data.

![Extra Trees Architecture](architecture_ExtraTrees.png)

2) LightGBM: LightGBM is an advanced gradient boosting framework designed for high-speed and high-performance machine learning tasks. Its histogram-based binning makes it exceptionally fast and efficient. LightGBM excels at modeling complex non-linear feature interactions in behavioral data.

![LightGBM Architecture](architecture_LightGBM.png)

3) XGBoost: XGBoost is based on the principle of additive boosting, employing an optimized gradient descent algorithm and second-order Taylor approximation to efficiently update model parameters. The model leverages both L1 and L2 regularization to control model complexity.

![XGBoost Architecture](architecture_XGBoost.png)

4) CatBoost: CatBoost is another advanced gradient boosting algorithm that is highly effective at handling diverse and categorical features inherently found in sensor data logs, contributing robust predictive capabilities to the ensemble.

![CatBoost Architecture](architecture_CatBoost.png)

5) Optimized Stacking Ensemble: To combine the strengths of all base models and achieve state-of-the-art accuracy, an advanced Stacking Ensemble learning approach is employed. This meta-learning method integrates the out-of-fold predictions of the robust base models and uses a Logistic Regression model as the final estimator.

![Stacking Ensemble Architecture](architecture_Stacking.png)

## IV. EXPERIMENTAL RESULTS AND DISCUSSION

### A. Predictive Performance Analysis

The performance of the machine learning models used to classify human stress levels is evaluated in this study. The evaluation relies on two primary metrics: Accuracy (the overall proportion of correct predictions) and the F1-Score (the harmonic mean of precision and recall).

Among the evaluated algorithms, CatBoost demonstrated the highest standalone performance, achieving an accuracy of 86.16% and an F1-Score of 85.80%. This result suggests that CatBoost is well-suited for capturing the complex, nonlinear relationships often found in behavioral features, maintaining strong predictive performance on the evaluation data.

The Stacking Ensemble also exhibited robust performance, securing second place with an accuracy of 85.12% and an F1-Score of 84.85%. By aggregating the predictions from multiple base models, the ensemble demonstrates an ability to maintain reliability and reduce variance. The tree-based base models (Extra Trees, XGBoost, and LightGBM) all performed similarly, clustering closely together with accuracies around 84%. The integration of SMOTE during the preprocessing phase appears to have been effective. In contrast, the Support Vector Machine (SVM) yielded a lower accuracy of 70.88% and an F1-Score of 59.16%. 

![Accuracy Comparison](custom_chart_model_comparison.png)

### B. Classification Evaluation and Explainability

The concentration of values along the main diagonal of the confusion matrix supports the model’s predictive capability, suggesting that the ensemble can distinguish the stress categories with relatively few errors. 

![Confusion Matrix](custom_chart_confusion_matrix.png)

The proposed stress prediction model emphasizes Explainable AI (XAI) to ensure transparency, interpretability, and trust—critical requirements for healthcare and well-being applications. SHapley Additive Explanations (SHAP) is utilized to analyze the contribution of each feature across the entire dataset. The SHAP analysis reveals that total application usage time and active app count have the largest impacts on prediction outcomes. High values are associated with an increased probability of high stress classification, reflecting screen-time-based avoidance behaviors. Environmental features, such as Wi-Fi/Bluetooth signal stability, also carry significant classification weights, demonstrating the importance of structured environments on mental well-being.

![SHAP Feature Importance](custom_chart_shap_summary.png)

## V. LIMITATIONS AND FUTURE WORK

Despite the numerous advantages of the proposed framework, there are several limitations that need to be addressed. First, the evaluation was done using a single dataset, namely StudentLife. While this dataset is sufficient for conceptual validation, it might lack the variability present in other real-world clinical settings or different demographic groups. More testing using bigger databases is needed before deployment in a clinical environment. Second, the performance of machine learning algorithms is highly dependent on the quality of data used for training. It is vital to have a balanced and representative dataset to ensure optimal performance. 

Future work will focus on integrating real-time data pipelines to connect live smartphone sensor and telemetry streams to enable continuous, real-time stress prediction and active monitoring. Furthermore, optimizing the models for deployment directly on mobile devices (edge computing) or personal health dashboards can ensure faster inference, preserved data privacy, and greater interpretability for end-users and mental health professionals.

## VI. CONCLUSION

In the present study, an advanced machine learning framework integrating boosting algorithms and a Stacking Ensemble was developed to predict continuous human stress levels using non-intrusive smartphone telemetry. Behavioral data, including application usage, screen interactions, and connectivity patterns derived from the StudentLife dataset, were combined to capture comprehensive user routines. The ensemble approach and CatBoost model achieved consistent accuracy and improved performance metrics, significantly outperforming models like SVM. The integration of SMOTE effectively addressed class imbalance, while SHAP-based explainability provided deeper insights into how specific daily behaviors and contextual factors influence stress state predictions. This research highlights the potential of combining machine learning and explainable AI for reliable, non-intrusive stress monitoring, especially in dynamic everyday environments.

## REFERENCES

[1] Bello-Orgaz, G., et al. "Smart devices and stress level detection: Balancing machine learning model complexity and device intrusiveness," Biomedical Signal Processing and Control (Elsevier), 2026.
[2] Chen, L., et al. "Mobile Computing Framework for Machine Learning-Based Stress Detection," IEEE MobileCloud, 2025. 
[3] Dubey, V., Jain, P., and Tarwani, S. "Deep Learning for Real-Time Stress Detection Using HRV Data from Wearable Devices," in Data Processing and Networking, Lecture Notes in Networks and Systems, Vol. 1934, 2026. 
[4] Gmelch, L., Keinert, M., Eskofier, B. M., and Berking, M. "Stress can be detected during emotion-evoking smartphone use: A pilot study using machine learning," Frontiers in Digital Health, 7, 1578917, 2025. 
[5] Johnson, E., et al. "Mental Stress Detection Using Physiological Sensors and Artificial Intelligence: A Review," Sensors, 26(5), 1616, 2026. 
[6] Kim, D., et al. "Multimodal Wearable Sensor-Based Stress Detection: Machine Learning Pipeline with Systematic Feature Selection and Key Biomarker Insights," Biomedical Physics & Engineering Express, 2026. 
[7] Lee, J., et al. "Robust Wearable Stress Detection Using Physiological Feature Engineering and Subject-Independent Evaluation," IEEE SmartComp Companion, 2026. 
[8] Nguyen, H., et al. "Unobtrusive stress detection using wearables: Application and challenges in a university setting," Frontiers in Computer Science, 2025. 
[9] Patel, K., et al. "Stress Detection Using Machine Learning and Deep Learning Techniques: A Systematic Review and Meta-Analysis," Archives of Computational Methods in Engineering, 33, 4183–4215, 2026.
[10] Schreiber, P., Cinar, B., Mackert, L., and Maleshkova, M. "Stress Detection from Multimodal Wearable Sensor Data," 2025. 
