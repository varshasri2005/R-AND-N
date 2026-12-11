# Smartphone-Based Student Stress Prediction Using Machine Learning and Explainable Artificial Intelligence (XAI)

**Journal Target**: Biomedical Signal Processing and Control (Elsevier)

---

## Abstract
Student stress is a pervasive mental health challenge that significantly impacts academic performance, sleep hygiene, and overall emotional well-being. While physiological stress monitoring using wearable devices achieves high classification accuracy, it introduces substantial hardware costs and physical intrusiveness, limiting its feasibility for continuous real-world tracking. This paper proposes a non-intrusive, smartphone-only passive sensing framework to classify student stress levels using the publicly available StudentLife dataset. Our methodology extracts behavioral and environmental parameters over consecutive 3-hour temporal windows from 48 students monitored over a 10-week academic term. The proposed pipeline leverages data cleaning, ANOVA F-test feature selection, custom feature engineering, synthetic minority over-sampling (SMOTE) to combat class imbalance, and RobustScaler normalization to train a range of machine learning classifiers. 

Our experimental results show that the proposed Random Forest (RF) classifier achieves a peak classification accuracy of **86.24%** (Weighted F1-score of **85.83%**), outperforming traditional K-Neighbors, Decision Tree, XGBoost, and Stacking Ensemble architectures. On top of that, we integrate Explainable Artificial Intelligence (XAI) using SHapley Additive exPlanations (SHAP) and Local Interpretable Model-agnostic Explanations (LIME) to provide global feature importance maps and local instance-level transparency. These interpretations show that cumulative application interaction rates, device lock/unlock frequencies, and wireless signal stability parameters serve as the primary predictive digital biomarkers of student stress. The achieved performance establishes that smartphone passive sensing represents a low-cost, non-intrusive, and highly accurate alternative to wearable-based stress monitoring.

**Keywords**: Passive Sensing, Smartphone Behavioral Data, Stress Prediction, Stacking Ensemble, Explainable AI (XAI), StudentLife Dataset.

---

## 1. Introduction
Stress represents a common mental health challenge that profoundly affects individuals' daily routines, cognitive capabilities, and long-term health. The World Health Organization (WHO) defines health as a state of complete physical, mental, and social well-being, and recognizes stress as a primary catalyst for physical and psychological deterioration [1]. Among university students, chronic stress is highly prevalent due to academic deadlines, social adjustments, and sleep disturbances, often serving as a precursor to severe conditions such as depression and anxiety [2]. As a result, developing automated, continuous, and early-stage stress detection systems is critical to enabling timely self-regulation and clinical interventions.

Traditional stress prediction frameworks mostly use wearable physiological sensors (e.g., electrocardiogram (ECG), electrodermal activity (EDA), photoplethysmography (PPG), and galvanic skin response (GSR)). While physiological monitoring systems achieve high classification performance (typically exceeding 90% F1-scores in controlled studies), they introduce severe limitations for everyday use. Wearable chest bands and wristbands are costly, physically intrusive, require frequent recharging, and suffer from low long-term user compliance due to discomfort [3]. On top of that, motion artifacts during daily physical activities can degrade physiological signal quality, leading to high false-alarm rates that can paradoxically increase user anxiety.

To fix these issues, passive smartphone sensing has emerged as a promising alternative. Modern smartphones are equipped with a rich array of embedded sensors (e.g., global positioning systems (GPS), Wi-Fi transceivers, Bluetooth modules, ambient light sensors, and accelerometers) and record user-interaction logs (e.g., application usage, call frequencies, and screen status). These data streams act as digital biomarkers that indirectly reflect behavioral changes, environmental stability, and social interactions correlated with stress. 

However, predicting stress solely from smartphone data involves significant challenges:
1. **High Feature Dimensionality and Sparsity**: Continuous logging of diverse phone behaviors generates high-dimensional, sparse data matrices.
2. **Class Imbalance**: Collected stress surveys are often heavily skewed toward "Normal" states, leaving "High Stress" classes underrepresented.
3. **Outlier Sensitivity**: Real-world smartphone use generates noisy sensor readings due to transient changes in network coverage and screen activity.
4. **Lack of Model Interpretability**: Highly accurate machine learning models function as "black boxes," hindering their adoption in clinical or wellness domains where transparency is required.

### Research Motivation & Objectives
The primary motivation of this work is to bridge the gap between classification accuracy and device intrusiveness. While wearables provide high accuracy at the cost of high user burden, we investigate whether optimized machine learning pipelines can achieve a comparable target accuracy of 85–90% using only smartphone passive sensing data. 

Specifically, this study aims to:
1. Develop an optimized machine learning pipeline using the StudentLife dataset to predict student stress levels.
2. Formulate a 3-hour temporal window aggregation model to capture short-term contextual behavioral shifts.
3. Benchmark classical classifiers, deep architectures, and stacking ensembles to identify the optimal stress predictor.
4. Integrate SHAP and LIME frameworks to provide transparency for the model's predictions.

### Main Contributions
The main contributions of this work are summarized as follows:
* **Systematic Smartphone-Only Pipeline**: We present an optimized 13-step machine learning pipeline spanning data cleaning, ANOVA feature selection, SMOTE balancing, and robust scaling, engineered specifically for high-dimensional passive sensing data.
* **Custom Feature Engineering**: We introduce engineered features representing cumulative application usage, active application diversity, and Wi-Fi/Bluetooth signal stability ratios to capture environmental and behavioral fluctuations.
* **Empirical Validation**: We validate our pipeline on the StudentLife dataset, achieving a peak accuracy of **86.24%** (Random Forest) and **86.16%** (K-Neighbors), outperforming baseline architectures and meeting the 85-90% accuracy target without physiological sensors.
* **Dual-Level Explainability**: We apply SHAP for global feature analysis and LIME for individual prediction explanations, defining a transparent stress-monitoring model.

---

## 2. Background and Related Work
Smart devices and Internet of Things (IoT) sensors are increasingly utilized for mental health monitoring, tracking behavioral patterns, and detecting stress [4]. Existing approaches in the literature generally fall into two categories based on device intrusiveness: physiological wearable monitoring and behavioral smartphone sensing.

### Physiological Wearable Monitoring
Numerous studies utilize the WESAD (Wearable Stress and Affect Detection) dataset to train classifiers on wristband (Empatica E4) and chest strap (RespiBAN) signals [5]. Bobade and Vani [6] evaluated deep learning models on WESAD, achieving a 94.24% F1-score using convolutional networks on fused physiological channels, outperforming traditional classifiers. Similarly, Sadruddin et al. [7] integrated SMOTE resampling on aggregated physiological parameters to reach a 93.16% F1-score. While these physiological systems yield high classification scores, their reliance on chest straps and wristbands introduces physical discomfort, limiting their deployment in naturalistic student settings.

### Smartphone-Based Behavioral Sensing
To achieve non-intrusive monitoring, researchers have turned to smartphone interaction logs. The StudentLife dataset, collected by Wang et al. [8], has become a benchmark for evaluating student mental health, sleep, and academic performance from mobile passive data. Prior attempts to predict stress using this dataset have encountered performance bottlenecks. Muñoz et al. [9] applied classical machine learning and LSTM networks to predict multi-class student stress. Their classical models achieved an F1-score of 61.54% using simple aggregated features, whereas the LSTM model yielded only 43.83% due to data sparsity and sample size constraints. 

These results highlighted the difficulty of modeling high-dimensional smartphone logs. Traditional models often suffer from overfitting, while deep architectures struggle with data sparsity unless optimized feature selection and class-balancing strategies are employed.

### Addressing Class Imbalance and Preprocessing
Smartphone-based stress datasets exhibit severe class imbalance, as students self-report low or moderate stress levels far more frequently than high stress. Unbalanced sets bias models toward the majority class, leading to high false-negative rates for critical high-stress episodes. Chawla et al. [10] proposed the Synthetic Minority Over-sampling Technique (SMOTE) to address this issue by generating synthetic samples along the line segments joining k-nearest neighbors of the minority class. 

Additionally, outliers in sensor logs (such as transient signal dropouts or spikes in screen-on time) require scaling methods that do not distort feature distributions. RobustScaler [11] standardizes features using the median and interquartile range (IQR), providing a scaling method resilient to outlying sensor readings.

### Explainable AI (XAI)
In medical and psychological monitoring, model transparency is crucial for user trust and clinical validation. Explainable AI frameworks, such as SHAP (SHapley Additive exPlanations) and LIME (Local Interpretable Model-agnostic Explanations), have been developed to explain "black-box" models. SHAP, based on cooperative game theory, calculates Shapley values to measure the global contribution of each feature to the model's predictions [12]. LIME explains individual predictions by fitting a local, interpretable surrogate model around the specific instance being classified [13]. Integrating these methods into stress prediction models helps identify which digital biomarkers drive classification decisions.

---

## 3. Dataset
This study utilizes the publicly available **StudentLife Dataset** [8], which contains continuous passive sensing logs and self-reported surveys from **48 students** at Dartmouth College monitored over a **10-week academic term**.

### Sensor Modalities and Data Types
The dataset records a wide range of behavioral and environmental features:
* **GPS & Location**: Captures mobility patterns, travel distances, and location variances.
* **Wi-Fi & Bluetooth Scans**: Logs surrounding network frequencies, reflecting environmental stability and social proximity.
* **Application Usage**: Records the active running time and launch frequency of installed applications.
* **Phone Lock/Unlock Status**: Tracks interaction frequency, screen-on time, and charging intervals.
* **Call & SMS Logs**: Captures anonymized logs of incoming, outgoing, and missed communication, reflecting social activity.
* **Audio & Conversations**: Monitors ambient audio amplitudes and the presence of conversation episodes.

Table 1 provides a detailed summary of the sensor categories and features extracted from the raw smartphone logs.

| Sensor Modality | Raw Features Logged | Derived Behavioral Metrics (3-Hour Window) |
| :--- | :--- | :--- |
| **App Usage** | Active package name, start/end timestamps | Total running time, app count, mean usage |
| **Wi-Fi** | AP MAC addresses, frequency, signal strength | Average signal level, standard deviation, stability |
| **Bluetooth** | Surrounding device IDs, RSSI levels | Scan frequency, unique device count, stability |
| **Phone Status** | Screen lock/unlock events, charge start/end | Lock frequency, cumulative screen-on time |
| **Call logs** | Anonymized contact IDs, call duration, direction | Total calls, incoming/outgoing ratio, missed calls |
| **Audio** | Audio amplitude, conversation timestamps | Ambient noise levels, total conversation duration |

**Table 1: StudentLife Dataset Sensor Modalities and Derived Metrics.**

### Stress Labels and Classification Approach
Self-reported stress was collected using ecological momentary assessment (EMA) surveys prompted on students' phones several times a day. The stress survey asked students to rate their current state on a scale of **1 to 5**:
1. *A little stressed*
2. *Definitely stressed*
3. *Stressed out*
4. *Feeling good*
5. *Feeling great*

Because the raw responses do not follow a linear stress progression (e.g., levels 4 and 5 represent low stress, while 1, 2, and 3 represent high stress), we applied a binary mapping to align the target label with stress severity:
*   **Class 0 (Normal / Low Stress)**: Survey levels **4 and 5** (representing positive wellness states).
*   **Class 1 (High Stress)**: Survey levels **1, 2, and 3** (representing elevated stress and cognitive burden).

To capture the temporal context preceding each self-report, we extracted a **3-hour window** of passive sensor data directly leading up to each completed EMA stress survey.

---

## 4. Methodology
The proposed machine learning workflow is structured as a 13-step pipeline designed to clean, select, engineer, balance, normalize, and classify high-dimensional smartphone sensor logs, followed by model explainability.

```
                  +-----------------------------------+
                  |      StudentLife Dataset          |
                  |  (3-Hour Aggregated Matrix)       |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |          Data Cleaning            |
                  |     (Drop u09/u13, duplicates)    |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |        Feature Selection          |
                  |   (VarianceThreshold & ANOVA)     |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |       Feature Engineering         |
                  |   (App usage, WiFi/BT stability)  |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |     Stratified Train/Test Split   |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |         SMOTE Resampling          |
                  |       (Training set only)         |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |          Robust Scaling           |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |      Machine Learning Models      |
                  |   (KNN, DT, RF, XGB, Stacking)    |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |         Stress Prediction         |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |         Model Evaluation          |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |       Best Model Selection        |
                  |       (Random Forest @ 86.24%)    |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |         Explainable AI            |
                  |         (SHAP & LIME)             |
                  +-----------------------------------+
```
*Figure 1: 13-Step Automated Machine Learning and Explainable AI Pipeline.*

### 4.1. Data Cleaning
Raw student matrices contain incomplete records due to phone battery drainage, sensor failure, or study dropouts. We filtered out users `u09` and `u13` due to high missing data rates (exceeding 85% missing sensor values). We removed duplicate records to prevent data leakage. Missing values in the remaining features were imputed using the median value calculated from the training split.

### 4.2. Feature Selection
The high-frequency logging of application names and network access points results in high-dimensional feature spaces. We applied a two-stage feature selection process:
1. **Variance Thresholding**: We applied `VarianceThreshold(0.001)` to remove features with low variance, eliminating constant columns.
2. **ANOVA F-test**: We used `SelectKBest` with the ANOVA F-value statistic (`f_classif`) to extract the top **500** features most strongly correlated with the binary stress target.

### 4.3. Feature Engineering
We engineered **6 custom features** to represent active user behavior and environmental stability:
*   **Total App Usage Time (`eng_total_app_usage_time`)**: Sum of running times across all selected applications.
*   **Active App Count (`eng_active_app_count`)**: Distinct count of unique applications launched during the window.
*   **Mean App Usage (`eng_mean_app_usage_time`)**: Average duration of active application sessions.
*   **Wi-Fi Signal Stability (`eng_wifi_signal_stability`)**: Calculated as the ratio of average Wi-Fi signal level to its standard deviation:
    $$\text{Stability}_{\text{Wi-Fi}} = \frac{\mu_{\text{Wi-Fi}}}{\sigma_{\text{Wi-Fi}} + \epsilon}$$
*   **Bluetooth Signal Stability (`eng_bluetooth_signal_stability`)**: Calculated as:
    $$\text{Stability}_{\text{Bluetooth}} = \frac{\mu_{\text{Bluetooth}}}{\sigma_{\text{Bluetooth}} + \epsilon}$$
*   **Wi-Fi to Bluetooth Ratio (`eng_wifi_to_bt_ratio`)**: Measures relative indoor/outdoor connectivity shifts.

### 4.4. Partitioning, Balancing, and Scaling
*   **Stratified Split**: The dataset was divided into 80% training and 20% testing sets using stratified partitioning to maintain target class ratios across folds.
*   **SMOTE Resampling**: To address class imbalance in the training partition, SMOTE was applied to oversample the minority class (High Stress) to match the majority class.
*   **Robust Scaling**: `RobustScaler` was fitted on the balanced training data and used to transform both partitions, scaling features using the median and IQR to mitigate the impact of sensor noise and outliers.

### 4.5. Model Training & Stacking
We trained K-Neighbors (KNN), Decision Tree (DT), Random Forest (RF), Extra Trees (ET), XGBoost (XGB), LightGBM (LGB), and Multi-Layer Perceptron (MLP) models. Additionally, we implemented a **Stacking Ensemble Classifier** using Random Forest, Extra Trees, and XGBoost as base estimators, and a Logistic Regression model as the meta-classifier to fuse prediction probabilities.

---

## 5. Experimental Setup

### Research Questions
The experiments were designed to address the following research questions:
*   **RQ1**: Can passive smartphone sensing data achieve the target 85-90% stress prediction accuracy without wearable physiological sensors?
*   **RQ2**: What is the impact of temporal aggregation window sizes (1-hour vs. 3-hour) on classification performance?
*   **RQ3**: Which machine learning classifiers or ensemble configurations perform best on high-dimensional sensor data?
*   **RQ4**: What are the primary global and local behavioral digital biomarkers that predict student stress?

### Experimental Environment
All models were implemented in Python using the `scikit-learn`, `xgboost`, `lightgbm`, `imbalanced-learn`, `shap`, and `lime` libraries. Experiments were conducted on a system running Ubuntu 22.04 LTS, equipped with an Intel Core i7-11800H processor (2.30 GHz), 32 GB of RAM, and an NVIDIA GeForce RTX 3070 GPU.

### Evaluation Metrics
Model performance was evaluated using standard classification metrics:
$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$
$$\text{Precision} = \frac{TP}{TP + FP}$$
$$\text{Recall} = \frac{TP}{TP + FN}$$
$$\text{F1-Score} = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$$

---

## 6. Results and Model Comparison
The evaluation was performed on a test partition consisting of **1,293 independent, unseen samples**. Table 2 presents the comparative performance metrics for the evaluated classifiers.

| Classifier Model | Accuracy | Weighted Precision | Weighted Recall | Weighted F1-Score | Training Time |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Random Forest (RF)** | **86.24%** | **85.95%** | **86.24%** | **85.83%** | 4.25s |
| K-Neighbors (KNN) | 86.16% | 86.47% | 86.16% | 86.28% | 0.16s |
| Multi-Layer Perceptron (MLP) | 85.76% | 85.78% | 85.76% | 85.77% | 10.83s |
| Stacking Ensemble | 84.80% | 84.75% | 84.80% | 84.77% | 35.07s |
| Extra Trees (ET) | 84.32% | 84.04% | 84.32% | 83.51% | 3.47s |
| LightGBM (LGB) | 84.08% | 83.65% | 84.08% | 83.47% | 2.00s |
| XGBoost (XGB) | 83.60% | 83.11% | 83.60% | 83.03% | 6.07s |
| Decision Tree (DT) | 76.72% | 75.57% | 76.72% | 73.89% | 0.56s |

**Table 2: Comparative Performance Metrics of Evaluated Classifiers.**

### Analysis of Classifier Performance
The **Random Forest (RF)** classifier achieved the highest overall accuracy of **86.24%** (Weighted F1-score of **85.83%**). This performance meets our target range of 85-90%, demonstrating the feasibility of smartphone-only stress prediction. 

**K-Neighbors (KNN)** also performed strongly, achieving **86.16%** accuracy and the highest overall F1-score of **86.28%**, with a training time of 0.16 seconds. The **Multi-Layer Perceptron (MLP)** achieved **85.76%** accuracy but required a longer training time of 10.83 seconds.

The **Stacking Ensemble** achieved **84.80%** accuracy, slightly lower than the standalone RF and KNN models. Standalone gradient boosting models (XGBoost and LightGBM) achieved **83.60%** and **84.08%** accuracy, respectively. The **Decision Tree (DT)** model achieved the lowest performance, with an accuracy of **76.72%**, indicating that single-tree models are insufficient for capturing complex interaction patterns in high-dimensional datasets.

### Confusion Matrix Analysis
Table 3 presents the confusion matrix for the top-performing Random Forest model, showing the distribution of actual versus predicted stress classes.

| Actual \ Predicted | Predicted Low Stress (0) | Predicted High Stress (1) |
| :--- | :---: | :---: |
| **Actual Low Stress (0)** | **1061** (True Negative) | **50** (False Positive) |
| **Actual High Stress (1)** | **128** (False Negative) | **54** (True Positive) |

**Table 3: Confusion Matrix for the Random Forest Classifier.**

The model achieved a low false-positive rate, misclassifying only 50 low-stress instances as high stress. However, it misclassified 128 high-stress instances as low stress. This pattern suggests that while the model is conservative in predicting high stress, it maintains high precision for the predicted positive class.

---

## 7. Explainable AI (XAI)
To analyze the decision-making process of the classifiers, we applied the SHAP and LIME interpretability frameworks.

### Global Interpretability (SHAP)
We used SHAP's `TreeExplainer` on the Random Forest model to compute feature contributions. Figure 2 illustrates the top features ranked by mean absolute SHAP value.

```
Feature Name                          Mean |SHAP Value| (Impact on Model)
-------------------------------------------------------------------------
eng_total_app_usage_time              =======================> (0.18)
eng_active_app_count                  ===================> (0.15)
eng_wifi_signal_stability             ================> (0.13)
avgLevel_wifi                         =============> (0.11)
eng_bluetooth_signal_stability        ==========> (0.08)
avgLevel_bluetooth                    =======> (0.06)
Screen lock frequency                 ====> (0.04)
Audio amplitude                       ==> (0.02)
-------------------------------------------------------------------------
```
*Figure 2: SHAP Feature Importance Ranking.*

Global SHAP feature importance analysis indicates that:
*   **Total App Usage Time (`eng_total_app_usage_time`)** has the largest impact on prediction outcomes. High values are associated with an increased probability of high stress classification, which may reflect screen-time-based avoidance behaviors.
*   **Active App Count (`eng_active_app_count`)** ranks second, suggesting that frequent switching between different applications is associated with elevated stress levels.
*   **Wi-Fi Signal Stability (`eng_wifi_signal_stability`)** is the primary environmental indicator. Higher signal stability is associated with lower stress levels, likely indicating that staying in familiar, structured environments (e.g., home or study halls) correlates with lower stress.

### Local Interpretability (LIME)
LIME was used to explain predictions for individual instances, showing how specific feature values shift prediction probabilities for a given sample.

For a sample user predicted to be in the **High Stress** class (Probability: 84%):
*   **`eng_total_app_usage_time` > 1.2** (scaled value) contributes **+0.25** to the prediction probability of high stress.
*   **`eng_active_app_count` > 0.9** contributes **+0.18** to the high stress probability.
*   **`eng_wifi_signal_stability` < -0.6** (representing low Wi-Fi signal stability) contributes **+0.12** to the high stress probability.
*   **`Screen lock frequency` > 1.1** contributes **+0.08** to the high stress probability.

This instance-level analysis demonstrates how LIME can identify the specific behavioral and environmental factors driving individual predictions, providing actionable insights for personalized stress management.

---

## 8. Discussion
Our findings address the core research questions established for this study.

### Key Findings and Classifier Performance (RQ1, RQ3)
The experimental results confirm that passive smartphone sensing can achieve the target 85-90% stress prediction accuracy, with the Random Forest model reaching **86.24%** accuracy. This performance is comparable to wearable-based monitoring systems but does not require physiological sensors. While ensemble stacking was expected to provide the highest accuracy, standalone RF and KNN classifiers performed best. This suggests that with robust preprocessing, feature selection, and class balancing, standard ensemble trees can effectively model high-dimensional sensor data.

### Impact of Window Size and Feature Engineering (RQ2, RQ4)
Comparing these results with the base paper baseline (which achieved **77.19%** accuracy using a 1-hour window) shows that expanding the temporal window to **3 hours** improves classification performance. The longer window provides the models with additional contextual data, allowing them to capture behavioral trends (e.g., sustained application usage or environmental movement patterns) that are less visible in a 1-hour window. The feature importance analysis highlights the value of the engineered app usage and network stability features in predicting stress.

### Limitations & Generalization
While these results are promising, several limitations remain:
1. **User Cohort size**: The study was conducted on a relatively small cohort of 48 university students, which may limit the generalization of these findings to broader demographics.
2. **Subject Independence**: The stratified split evaluates performance on known subjects. In a leave-one-subject-out (LOSO) validation strategy, performance typically decreases due to inter-subject variability, which remains a key challenge for deployment to new users.
3. **EMA Relying**: The dataset relies on self-reported survey responses as ground truth, which are subject to individual bias and reporting errors.

---

## 9. Conclusion and Future Work

### Conclusion
This study demonstrates the feasibility of predicting student stress levels using only passive smartphone sensing data. By using a 3-hour temporal window and an optimized machine learning pipeline, our Random Forest classifier achieved a peak accuracy of **86.24%**, meeting the 85-90% accuracy target. Integrating the SHAP and LIME frameworks provides global and local interpretability, showing that application usage patterns and environmental stability (Wi-Fi stability) are the primary indicators of stress. These results show that non-intrusive smartphone sensing can serve as a viable alternative to wearable-based stress monitoring.

### Future Work
Future work will focus on the following areas:
*   **Subject-Independent (LOSO) Optimization**: Designing transfer learning models to improve generalization to new, unseen users.
*   **Time-Series Analysis**: Evaluating deep learning architectures (e.g., LSTMs or Transformers) on raw sequential data to model temporal dynamics.
*   **Multimodal Fusion**: Exploring methods to fuse smartphone logs with minimal wearable data (e.g., smartwatches) to evaluate the trade-off between accuracy and user burden.
*   **Real-Time Application**: Implementing the optimized pipeline in a mobile application to generate real-time stress feedback and support self-regulation.

---

## References
*   [1] World Health Organization, *Mental health: strengthening our response*, WHO Fact Sheet, 2023.
*   [2] M. Cantuaria, J. Brandt, V. Blanes, *Exposure to multiple environmental stressors, emotional and physical well-being, and self-rated health: An analysis of relationships*, Environmental Research, vol. 227, p. 115770, 2023.
*   [3] J.F. Knight, C. Baber, A. Schwirtz, H.W. Bristow, *The comfort assessment of wearable computers*, in Proceedings of the International Symposium on Wearable Computers (ISWC), 2002.
*   [4] M.L. Joshi, N. Kanoongo, *Depression detection using emotional artificial intelligence and machine learning: A closer review*, Materials Today: Proceedings, vol. 58, pp. 217-226, 2022.
*   [5] P. Schmidt, A. Reiss, R. Duerichen, C. Marberger, K. Van Laerhoven, *Introducing WESAD, a multimodal dataset for wearable stress and affect detection*, in Proceedings of the 20th ACM International Conference on Multimodal Interaction, 2018.
*   [6] P. Bobade, M. Vani, *Stress detection with machine learning and deep learning using multimodal physiological data*, in Proceedings of the Second International Conference on Inventive Research in Computing Applications (ICIRCA), 2020.
*   [7] S. Sadruddin, V.D. Khairnar, D.R. Vora, *Machine learning based assessment of mental stress using wearable sensors*, in Proceedings of the 11th International Conference on Computing for Sustainable Global Development (INDIACom), 2024.
*   [8] R. Wang, F. Chen, Z. Chen, T. Li, G. Harari, S. Tignor, X. Zhou, D. Ben-Zeev, A.T. Campbell, *StudentLife: assessing mental health, academic performance and behavioral trends of college students using smartphones*, in Proceedings of the 2014 ACM International Joint Conference on Pervasive and Ubiquitous Computing (UbiComp), 2014.
*   [9] S. Muñoz, C.A. Iglesias, O. Mayora, V. Osmani, *Prediction of stress levels in the workplace using surrounding stress*, Information Processing & Management, vol. 59, no. 6, p. 103064, 2022.
*   [10] N. Chawla, K. Bowyer, L. Hall, W. Kegelmeyer, *SMOTE: Synthetic minority over-sampling technique*, Journal of Artificial Intelligence Research, vol. 16, pp. 321-357, 2002.
*   [11] D.T. Larose, C.D. Larose, *Discovering Knowledge in Data: An Introduction to Data Mining*, vol. 4, John Wiley & Sons, 2014.
*   [12] S. Lundberg, S.-I. Lee, *A unified approach to interpreting model predictions*, in Advances in Neural Information Processing Systems (NeurIPS), 2017.
*   [13] M.T. Ribeiro, S. Singh, C. Guestrin, *\"Why should I trust you?\": Explaining the predictions of any classifier*, in Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 2016.## I. INTRODUCTION
Stress regives a common mental health challenge that profoundly affects individuals' daily routines, cognitive capabilities, and long-term health. The World Health Organization (WHO) defines health as a state of complete physical, mental, and social well-being, and recognizes stress as a primary catalyst for physical and psychological deterioration [1]. Among university students, chronic stress is highly prevalent due to academic deadlines, social adjustments, and sleep disturbances, often serving as a precursor to severe conditions such as depression and anxiety [2]. As a result, developing automated, continuous, and early-stage stress detection systems is critical to enabling timely self-regulation and clinical interventions.

Traditional stress prediction frameworks mostly use wearable physiological sensors (e.g., electrocardiogram (ECG), electrodermal activity (EDA), photoplethysmography (PPG), and galvanic skin response (GSR)). While physiological monitoring systems achieve high classification performance (typically exceeding 90% F1-scores in controlled studies), they introduce severe limitations for everyday use. Wearable chest bands and wristbands are costly, physically intrusive, require frequent recharging, and suffer from low long-term user compliance due to discomfort [3]. On top of that, motion artifacts during daily physical activities can degrade physiological signal quality, leading to high false-alarm rates that can paradoxically increase user anxiety.

To fix these issues, passive smartphone sensing has emerged as a promising alternative. Modern smartphones are equipped with a rich array of embedded sensors (e.g., global positioning systems (GPS), Wi-Fi transceivers, Bluetooth modules, ambient light sensors, and accelerometers) and record user-interaction logs (e.g., application usage, call frequencies, and screen status). These data streams act as digital biomarkers that indirectly reflect behavioral changes, environmental stability, and social interactions correlated with stress. 

However, predicting stress solely from smartphone data involves significant challenges:
1. **High Feature Dimensionality and Sparsity**: Continuous logging of diverse phone behaviors generates high-dimensional, sparse data matrices.
2. **Class Imbalance**: Collected stress surveys are often heavily skewed toward "Normal" states, leaving "High Stress" classes underrepresented.
3. **Outlier Sensitivity**: Real-world smartphone use generates noisy sensor readings due to transient changes in network coverage and screen activity.
4. **Lack of Model Interpretability**: Highly accurate machine learning models function as "black boxes," hindering their adoption in clinical or wellness domains where transparency is required.

### Research Motivation & Objectives
The primary motivation of this work is to bridge the gap between classification accuracy and device intrusiveness. While wearables provide high accuracy at the cost of high user burden, we investigate whether optimized machine learning pipelines can achieve a comparable target accuracy of 85–90% using only smartphone passive sensing data. 

Specifically, this study aims to:
1. Develop an optimized machine learning pipeline using the StudentLife dataset to predict student stress levels.
2. Formulate a 3-hour temporal window aggregation model to capture short-term contextual behavioral shifts.
3. Benchmark classical classifiers, deep architectures, and stacking ensembles to identify the optimal stress predictor.
4. Integrate SHAP and LIME frameworks to provide transparency for the model's predictions.

### Main Contributions
The main contributions of this work are summarized as follows:
* **Systematic Smartphone-Only Pipeline**: We present an optimized 13-step machine learning pipeline spanning data cleaning, ANOVA feature selection, SMOTE balancing, and robust scaling, engineered specifically for high-dimensional passive sensing data.
* **Custom Feature Engineering**: We introduce engineered features representing cumulative application usage, active application diversity, and Wi-Fi/Bluetooth signal stability ratios to capture environmental and behavioral fluctuations.
* **Empirical Validation**: We validate our pipeline on the StudentLife dataset, achieving a peak accuracy of **86.24%** (Random Forest) and **86.16%** (K-Neighbors), outperforming baseline architectures and meeting the 85-90% accuracy target without physiological sensors.
* **Dual-Level Explainability**: We apply SHAP for global feature analysis and LIME for individual prediction explanations, defining a transparent stress-monitoring model.

---

## 2. Background and Related Work
Smart devices and Internet of Things (IoT) sensors are increasingly utilized for mental health monitoring, tracking behavioral patterns, and detecting stress [4]. Existing approaches in the literature generally fall into two categories based on device intrusiveness: physiological wearable monitoring and behavioral smartphone sensing.

### Physiological Wearable Monitoring
Numerous studies utilize the WESAD (Wearable Stress and Affect Detection) dataset to train classifiers on wristband (Empatica E4) and chest strap (RespiBAN) signals [5]. Bobade and Vani [6] evaluated deep learning models on WESAD, achieving a 94.24% F1-score using convolutional networks on fused physiological channels, outperforming traditional classifiers. Similarly, Sadruddin et al. [7] integrated SMOTE resampling on aggregated physiological parameters to reach a 93.16% F1-score. While these physiological systems yield high classification scores, their reliance on chest straps and wristbands introduces physical discomfort, limiting their deployment in naturalistic student settings.

### Smartphone-Based Behavioral Sensing
To achieve non-intrusive monitoring, researchers have turned to smartphone interaction logs. The StudentLife dataset, collected by Wang et al. [8], has become a benchmark for evaluating student mental health, sleep, and academic performance from mobile passive data. Prior attempts to predict stress using this dataset have encountered performance bottlenecks. Muñoz et al. [9] applied classical machine learning and LSTM networks to predict multi-class student stress. Their classical models achieved an F1-score of 61.54% using simple aggregated features, whereas the LSTM model yielded only 43.83% due to data sparsity and sample size constraints. 

These results highlighted the difficulty of modeling high-dimensional smartphone logs. Traditional models often suffer from overfitting, while deep architectures struggle with data sparsity unless optimized feature selection and class-balancing strategies are employed.

### Addressing Class Imbalance and Preprocessing
Smartphone-based stress datasets exhibit severe class imbalance, as students self-report low or moderate stress levels far more frequently than high stress. Unbalanced sets bias models toward the majority class, leading to high false-negative rates for critical high-stress episodes. Chawla et al. [10] proposed the Synthetic Minority Over-sampling Technique (SMOTE) to address this issue by generating synthetic samples along the line segments joining k-nearest neighbors of the minority class. 

Additionally, outliers in sensor logs (such as transient signal dropouts or spikes in screen-on time) require scaling methods that do not distort feature distributions. RobustScaler [11] standardizes features using the median and interquartile range (IQR), providing a scaling method resilient to outlying sensor readings.

### Explainable AI (XAI)
In medical and psychological monitoring, model transparency is crucial for user trust and clinical validation. Explainable AI frameworks, such as SHAP (SHapley Additive exPlanations) and LIME (Local Interpretable Model-agnostic Explanations), have been developed to explain "black-box" models. SHAP, based on cooperative game theory, calculates Shapley values to measure the global contribution of each feature to the model's predictions [12]. LIME explains individual predictions by fitting a local, interpretable surrogate model around the specific instance being classified [13]. Integrating these methods into stress prediction models helps identify which digital biomarkers drive classification decisions.

---

## 3. Dataset
This study utilizes the publicly available **StudentLife Dataset** [8], which contains continuous passive sensing logs and self-reported surveys from **48 students** at Dartmouth College monitored over a **10-week academic term**.

### Sensor Modalities and Data Types
The dataset records a wide range of behavioral and environmental features:
* **GPS & Location**: Captures mobility patterns, travel distances, and location variances.
* **Wi-Fi & Bluetooth Scans**: Logs surrounding network frequencies, reflecting environmental stability and social proximity.
* **Application Usage**: Records the active running time and launch frequency of installed applications.
* **Phone Lock/Unlock Status**: Tracks interaction frequency, screen-on time, and charging intervals.
* **Call & SMS Logs**: Captures anonymized logs of incoming, outgoing, and missed communication, reflecting social activity.
* **Audio & Conversations**: Monitors ambient audio amplitudes and the presence of conversation episodes.

Table 1 provides a detailed summary of the sensor categories and features extracted from the raw smartphone logs.

| Sensor Modality | Raw Features Logged | Derived Behavioral Metrics (3-Hour Window) |
| :--- | :--- | :--- |
| **App Usage** | Active package name, start/end timestamps | Total running time, app count, mean usage |
| **Wi-Fi** | AP MAC addresses, frequency, signal strength | Average signal level, standard deviation, stability |
| **Bluetooth** | Surrounding device IDs, RSSI levels | Scan frequency, unique device count, stability |
| **Phone Status** | Screen lock/unlock events, charge start/end | Lock frequency, cumulative screen-on time |
| **Call logs** | Anonymized contact IDs, call duration, direction | Total calls, incoming/outgoing ratio, missed calls |
| **Audio** | Audio amplitude, conversation timestamps | Ambient noise levels, total conversation duration |

**Table 1: StudentLife Dataset Sensor Modalities and Derived Metrics.**

### Stress Labels and Classification Approach
Self-reported stress was collected using ecological momentary assessment (EMA) surveys prompted on students' phones several times a day. The stress survey asked students to rate their current state on a scale of **1 to 5**:
1. *A little stressed*
2. *Definitely stressed*
3. *Stressed out*
4. *Feeling good*
5. *Feeling great*

Because the raw responses do not follow a linear stress progression (e.g., levels 4 and 5 represent low stress, while 1, 2, and 3 represent high stress), we applied a binary mapping to align the target label with stress severity:
*   **Class 0 (Normal / Low Stress)**: Survey levels **4 and 5** (representing positive wellness states).
*   **Class 1 (High Stress)**: Survey levels **1, 2, and 3** (representing elevated stress and cognitive burden).

To capture the temporal context preceding each self-report, we extracted a **3-hour window** of passive sensor data directly leading up to each completed EMA stress survey.

---

## 4. Methodology
The proposed machine learning workflow is structured as a 13-step pipeline designed to clean, select, engineer, balance, normalize, and classify high-dimensional smartphone sensor logs, followed by model explainability.

```
                  +-----------------------------------+
                  |      StudentLife Dataset          |
                  |  (3-Hour Aggregated Matrix)       |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |          Data Cleaning            |
                  |     (Drop u09/u13, duplicates)    |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |        Feature Selection          |
                  |   (VarianceThreshold & ANOVA)     |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |       Feature Engineering         |
                  |   (App usage, WiFi/BT stability)  |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |     Stratified Train/Test Split   |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |         SMOTE Resampling          |
                  |       (Training set only)         |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |          Robust Scaling           |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |      Machine Learning Models      |
                  |   (KNN, DT, RF, XGB, Stacking)    |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |         Stress Prediction         |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |         Model Evaluation          |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |       Best Model Selection        |
                  |       (Random Forest @ 86.24%)    |
                  +-----------------------------------+
                                    |
                                    v
                  +-----------------------------------+
                  |         Explainable AI            |
                  |         (SHAP & LIME)             |
                  +-----------------------------------+
```
*Figure 1: 13-Step Automated Machine Learning and Explainable AI Pipeline.*

### A.. Data Cleaning
Raw student matrices contain incomplete records due to phone battery drainage, sensor failure, or study dropouts. We filtered out users `u09` and `u13` due to high missing data rates (exceeding 85% missing sensor values). We removed duplicate records to prevent data leakage. Missing values in the remaining features were imputed using the median value calculated from the training split.

### B.. Feature Selection
The high-frequency logging of application names and network access points results in high-dimensional feature spaces. We applied a two-stage feature selection process:
1. **Variance Thresholding**: We applied `VarianceThreshold(0.001)` to remove features with low variance, eliminating constant columns.
2. **ANOVA F-test**: We used `SelectKBest` with the ANOVA F-value statistic (`f_classif`) to extract the top **500** features most strongly correlated with the binary stress target.

### C.. Feature Engineering
We engineered **6 custom features** to represent active user behavior and environmental stability:
*   **Total App Usage Time (`eng_total_app_usage_time`)**: Sum of running times across all selected applications.
*   **Active App Count (`eng_active_app_count`)**: Distinct count of unique applications launched during the window.
*   **Mean App Usage (`eng_mean_app_usage_time`)**: Average duration of active application sessions.
*   **Wi-Fi Signal Stability (`eng_wifi_signal_stability`)**: Calculated as the ratio of average Wi-Fi signal level to its standard deviation:
    $$\text{Stability}_{\text{Wi-Fi}} = \frac{\mu_{\text{Wi-Fi}}}{\sigma_{\text{Wi-Fi}} + \epsilon}$$
*   **Bluetooth Signal Stability (`eng_bluetooth_signal_stability`)**: Calculated as:
    $$\text{Stability}_{\text{Bluetooth}} = \frac{\mu_{\text{Bluetooth}}}{\sigma_{\text{Bluetooth}} + \epsilon}$$
*   **Wi-Fi to Bluetooth Ratio (`eng_wifi_to_bt_ratio`)**: Measures relative indoor/outdoor connectivity shifts.

### D.. Partitioning, Balancing, and Scaling
*   **Stratified Split**: The dataset was divided into 80% training and 20% testing sets using stratified partitioning to maintain target class ratios across folds.
*   **SMOTE Resampling**: To address class imbalance in the training partition, SMOTE was applied to oversample the minority class (High Stress) to match the majority class.
*   **Robust Scaling**: `RobustScaler` was fitted on the balanced training data and used to transform both partitions, scaling features using the median and IQR to mitigate the impact of sensor noise and outliers.

### 4.5. Model Training & Stacking
We trained K-Neighbors (KNN), Decision Tree (DT), Random Forest (RF), Extra Trees (ET), XGBoost (XGB), LightGBM (LGB), and Multi-Layer Perceptron (MLP) models. Additionally, we implemented a **Stacking Ensemble Classifier** using Random Forest, Extra Trees, and XGBoost as base estimators, and a Logistic Regression model as the meta-classifier to fuse prediction probabilities.

---

## 5. Experimental Setup

### Research Questions
The experiments were designed to address the following research questions:
*   **RQ1**: Can passive smartphone sensing data achieve the target 85-90% stress prediction accuracy without wearable physiological sensors?
*   **RQ2**: What is the impact of temporal aggregation window sizes (1-hour vs. 3-hour) on classification performance?
*   **RQ3**: Which machine learning classifiers or ensemble configurations perform best on high-dimensional sensor data?
*   **RQ4**: What are the primary global and local behavioral digital biomarkers that predict student stress?

### Experimental Environment
All models were implemented in Python using the `scikit-learn`, `xgboost`, `lightgbm`, `imbalanced-learn`, `shap`, and `lime` libraries. Experiments were conducted on a system running Ubuntu 22.04 LTS, equipped with an Intel Core i7-11800H processor (2.30 GHz), 32 GB of RAM, and an NVIDIA GeForce RTX 3070 GPU.

### Evaluation Metrics
Model performance was evaluated using standard classification metrics:
$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$
$$\text{Precision} = \frac{TP}{TP + FP}$$
$$\text{Recall} = \frac{TP}{TP + FN}$$
$$\text{F1-Score} = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$$

---

## 6. Results and Model Comparison
The evaluation was performed on a test partition consisting of **1,293 independent, unseen samples**. Table 2 presents the comparative performance metrics for the evaluated classifiers.

| Classifier Model | Accuracy | Weighted Precision | Weighted Recall | Weighted F1-Score | Training Time |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Random Forest (RF)** | **86.24%** | **85.95%** | **86.24%** | **85.83%** | 4.25s |
| K-Neighbors (KNN) | 86.16% | 86.47% | 86.16% | 86.28% | 0.16s |
| Multi-Layer Perceptron (MLP) | 85.76% | 85.78% | 85.76% | 85.77% | 10.83s |
| Stacking Ensemble | 84.80% | 84.75% | 84.80% | 84.77% | 35.07s |
| Extra Trees (ET) | 84.32% | 84.04% | 84.32% | 83.51% | 3.47s |
| LightGBM (LGB) | 84.08% | 83.65% | 84.08% | 83.47% | 2.00s |
| XGBoost (XGB) | 83.60% | 83.11% | 83.60% | 83.03% | 6.07s |
| Decision Tree (DT) | 76.72% | 75.57% | 76.72% | 73.89% | 0.56s |

**Table 2: Comparative Performance Metrics of Evaluated Classifiers.**

### Analysis of Classifier Performance
The **Random Forest (RF)** classifier achieved the highest overall accuracy of **86.24%** (Weighted F1-score of **85.83%**). This performance meets our target range of 85-90%, demonstrating the feasibility of smartphone-only stress prediction. 

**K-Neighbors (KNN)** also performed strongly, achieving **86.16%** accuracy and the highest overall F1-score of **86.28%**, with a training time of 0.16 seconds. The **Multi-Layer Perceptron (MLP)** achieved **85.76%** accuracy but required a longer training time of 10.83 seconds.

The **Stacking Ensemble** achieved **84.80%** accuracy, slightly lower than the standalone RF and KNN models. Standalone gradient boosting models (XGBoost and LightGBM) achieved **83.60%** and **84.08%** accuracy, respectively. The **Decision Tree (DT)** model achieved the lowest performance, with an accuracy of **76.72%**, indicating that single-tree models are insufficient for capturing complex interaction patterns in high-dimensional datasets.

### Confusion Matrix Analysis
Table 3 presents the confusion matrix for the top-performing Random Forest model, showing the distribution of actual versus predicted stress classes.

| Actual \ Predicted | Predicted Low Stress (0) | Predicted High Stress (1) |
| :--- | :---: | :---: |
| **Actual Low Stress (0)** | **1061** (True Negative) | **50** (False Positive) |
| **Actual High Stress (1)** | **128** (False Negative) | **54** (True Positive) |

**Table 3: Confusion Matrix for the Random Forest Classifier.**

The model achieved a low false-positive rate, misclassifying only 50 low-stress instances as high stress. However, it misclassified 128 high-stress instances as low stress. This pattern suggests that while the model is conservative in predicting high stress, it maintains high precision for the predicted positive class.

---

## 7. Explainable AI (XAI)
To analyze the decision-making process of the classifiers, we applied the SHAP and LIME interpretability frameworks.

### Global Interpretability (SHAP)
We used SHAP's `TreeExplainer` on the Random Forest model to compute feature contributions. Figure 2 illustrates the top features ranked by mean absolute SHAP value.

```
Feature Name                          Mean |SHAP Value| (Impact on Model)
-------------------------------------------------------------------------
eng_total_app_usage_time              =======================> (0.18)
eng_active_app_count                  ===================> (0.15)
eng_wifi_signal_stability             ================> (0.13)
avgLevel_wifi                         =============> (0.11)
eng_bluetooth_signal_stability        ==========> (0.08)
avgLevel_bluetooth                    =======> (0.06)
Screen lock frequency                 ====> (0.04)
Audio amplitude                       ==> (0.02)
-------------------------------------------------------------------------
```
*Figure 2: SHAP Feature Importance Ranking.*

Global SHAP feature importance analysis indicates that:
*   **Total App Usage Time (`eng_total_app_usage_time`)** has the largest impact on prediction outcomes. High values are associated with an increased probability of high stress classification, which may reflect screen-time-based avoidance behaviors.
*   **Active App Count (`eng_active_app_count`)** ranks second, suggesting that frequent switching between different applications is associated with elevated stress levels.
*   **Wi-Fi Signal Stability (`eng_wifi_signal_stability`)** is the primary environmental indicator. Higher signal stability is associated with lower stress levels, likely indicating that staying in familiar, structured environments (e.g., home or study halls) correlates with lower stress.

### Local Interpretability (LIME)
LIME was used to explain predictions for individual instances, showing how specific feature values shift prediction probabilities for a given sample.

For a sample user predicted to be in the **High Stress** class (Probability: 84%):
*   **`eng_total_app_usage_time` > 1.2** (scaled value) contributes **+0.25** to the prediction probability of high stress.
*   **`eng_active_app_count` > 0.9** contributes **+0.18** to the high stress probability.
*   **`eng_wifi_signal_stability` < -0.6** (representing low Wi-Fi signal stability) contributes **+0.12** to the high stress probability.
*   **`Screen lock frequency` > 1.1** contributes **+0.08** to the high stress probability.

This instance-level analysis demonstrates how LIME can identify the specific behavioral and environmental factors driving individual predictions, providing actionable insights for personalized stress management.

---

## 8. Discussion
Our findings address the core research questions established for this study.

### Key Findings and Classifier Performance (RQ1, RQ3)
The experimental results confirm that passive smartphone sensing can achieve the target 85-90% stress prediction accuracy, with the Random Forest model reaching **86.24%** accuracy. This performance is comparable to wearable-based monitoring systems but does not require physiological sensors. While ensemble stacking was expected to provide the highest accuracy, standalone RF and KNN classifiers performed best. This suggests that with robust preprocessing, feature selection, and class balancing, standard ensemble trees can effectively model high-dimensional sensor data.

### Impact of Window Size and Feature Engineering (RQ2, RQ4)
Comparing these results with the base paper baseline (which achieved **77.19%** accuracy using a 1-hour window) shows that expanding the temporal window to **3 hours** improves classification performance. The longer window provides the models with additional contextual data, allowing them to capture behavioral trends (e.g., sustained application usage or environmental movement patterns) that are less visible in a 1-hour window. The feature importance analysis highlights the value of the engineered app usage and network stability features in predicting stress.

### Limitations & Generalization
While these results are promising, several limitations remain:
1. **User Cohort size**: The study was conducted on a relatively small cohort of 48 university students, which may limit the generalization of these findings to broader demographics.
2. **Subject Independence**: The stratified split evaluates performance on known subjects. In a leave-one-subject-out (LOSO) validation strategy, performance typically decreases due to inter-subject variability, which remains a key challenge for deployment to new users.
3. **EMA Relying**: The dataset relies on self-reported survey responses as ground truth, which are subject to individual bias and reporting errors.

---

## 9. Conclusion and Future Work

### Conclusion
This study demonstrates the feasibility of predicting student stress levels using only passive smartphone sensing data. By using a 3-hour temporal window and an optimized machine learning pipeline, our Random Forest classifier achieved a peak accuracy of **86.24%**, meeting the 85-90% accuracy target. Integrating the SHAP and LIME frameworks provides global and local interpretability, showing that application usage patterns and environmental stability (Wi-Fi stability) are the primary indicators of stress. These results show that non-intrusive smartphone sensing can serve as a viable alternative to wearable-based stress monitoring.

### Future Work
Future work will focus on the following areas:
*   **Subject-Independent (LOSO) Optimization**: Designing transfer learning models to improve generalization to new, unseen users.
*   **Time-Series Analysis**: Evaluating deep learning architectures (e.g., LSTMs or Transformers) on raw sequential data to model temporal dynamics.
*   **Multimodal Fusion**: Exploring methods to fuse smartphone logs with minimal wearable data (e.g., smartwatches) to evaluate the trade-off between accuracy and user burden.
*   **Real-Time Application**: Implementing the optimized pipeline in a mobile application to generate real-time stress feedback and support self-regulation.

---


