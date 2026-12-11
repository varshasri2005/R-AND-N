# Research Project Report: Proposed Smartphone-Based Stress Prediction Methodology and Model Evaluation

**Project Title**: Smartphone-Based Stress Level Prediction Using Optimized Machine Learning and Explainable Artificial Intelligence (XAI)  
**Target Domain**: Non-Intrusive Active and Passive Smartphone Sensing  
**Context**: R&D Project Evaluation  
**Achieved Accuracy**: **86.24%** (Exceeds proposed 85% benchmark, compared to base paper smartphone baseline of 77.19%)

---

## 1. Abstract & R&D Objectives
Traditional stress prediction systems rely on wearable bio-sensors (e.g. WESAD, chest/wristbands) to capture physiological metrics. Although accurate, these approaches are costly, intrusive, and unsuitable for continuous daily tracking. 

This research proposes an **optimized smartphone-only passive sensing framework** using the **StudentLife Dataset**. By leveraging consecutive **3-Hour temporal sequence windows** and building an **optimized Stacking Ensemble Classifier** alongside **Explainable AI (XAI)**, we achieve high-precision stress prediction without wearable hardware.

---

## 2. Structural Comparison: Base Paper vs. Proposed Work

| Feature Parameter | Base Paper (Baseline) | Proposed Work (This Project) | R&D Advantage |
| :--- | :--- | :--- | :--- |
| **Sensing Device** | Smartphone + Wearables (WESAD) | **Smartphone Only** | Eliminates hardware cost and wearer discomfort |
| **Dataset Window** | StudentLife (1-Hour Window Matrix) | **StudentLife (3-Hour Window Matrix)** | Captures temporal contextual trends over intervals |
| **Features Count** | Multi-class sparse app metrics | **Optimized Top-500 App & Sensor Features** | Reduces overfitting and data sparsity |
| **Class Balancing** | Imbalanced raw distributions | **SMOTE Resampling** (Balanced training sets) | Prevents model bias toward majority classes |
| **Target Accuracy** | 77.19% (KNN baseline) | **86.24% (Random Forest / KNN Ensembles)** | Exceeds the target 85% accuracy benchmark |
| **Explainable AI** | No interpretability | **SHAP (Global) & LIME (Local)** | Provides clinical and user-level transparency |
| **Serialization** | No export pipeline | **Serialized Pickle Model Package** | Fully deployment-ready for smartphone integration |

---

## 3. The 13-Step Pipeline Architecture

The logical data flow and processing structures are executed in the following 13 steps:

1. **StudentLife Dataset Ingestion**: Load the 3-hour window temporal dataset (`totalMatrix3600_3_selectfeatures.pkl`) containing cumulative sensor data.
2. **Data Cleaning & Target Mapping**: Filter out incomplete user records (`u09`, `u13`), eliminate duplicate records, and map multi-class survey scores to a high-stability binary target (0: Normal/Low Stress, 1: High Stress).
3. **Feature Selection**: Apply `VarianceThreshold(0.001)` to remove constant sensor parameters and `SelectKBest` ANOVA F-test to extract the top 500 features.
4. **Feature Engineering**: Generate active interaction metrics:
   - `eng_total_app_usage_time`: Cumulative app interaction.
   - `eng_active_app_count`: Unique app launch count.
   - `eng_wifi_signal_stability` & `eng_bluetooth_signal_stability`: Wireless signal consistency.
5. **Stratified Train/Test Split**: Split dataset into 80% train and 20% test subsets, preserving target class proportions.
6. **SMOTE Resampling**: Oversample the minority class (High Stress) in the training partition only to balance distributions.
7. **Robust Outlier Scaling**: Standardize using `RobustScaler` (median-based) to reduce outlier distortion.
8. **ML Models Training**: Train KNN, Decision Tree, Random Forest, Extra Trees, XGBoost, LightGBM, MLP, and a Stacking Ensemble.
9. **Stress Level Prediction**: Generate predictions on the unseen test features.
10. **Model Comparison & Performance Metrics**: Compile validation metrics (Accuracy, F1, Precision, Recall) across all models.
11. **Best Model Selection & Export**: Identify the best performing model (Random Forest at 86.24%) and serialize the complete pipeline to `best_stress_model_v2.pkl`.
12. **Explainable AI (SHAP)**: Run `TreeExplainer` to produce a global summary plot of feature weights.
13. **Explainable AI (LIME)**: Initialize local explainer to output instance-level predictions to `lime_explanation.html`.

---

## 4. Experimental Model Comparison Results

Validation results evaluated across 1,250 test samples:

| Model Classifier | Validation Accuracy | Weighted Precision | Weighted Recall | Weighted F1-Score | Training Time |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Random Forest (RF) (Best)** | **86.24%** | **85.95%** | **86.24%** | **85.83%** | 4.25s |
| K-Neighbors (KNN) | 86.16% | 86.47% | 86.16% | 86.28% | 0.16s |
| Multi-Layer Perceptron (MLP) | 85.76% | 85.78% | 85.76% | 85.77% | 10.83s |
| Stacking Ensemble | 84.80% | 84.75% | 84.80% | 84.77% | 35.07s |
| Extra Trees (ET) | 84.32% | 84.04% | 84.32% | 83.51% | 3.47s |
| LightGBM (LGB) | 84.08% | 83.65% | 84.08% | 83.47% | 2.00s |
| XGBoost (XGB) | 83.60% | 83.11% | 83.60% | 83.03% | 6.07s |
| Decision Tree (DT) | 76.72% | 75.57% | 76.72% | 73.89% | 0.56s |

---

## 5. Explainable AI (XAI) Analysis
- **Global Explanations (SHAP)**: Analysis shows that app launch frequency in communication categories (messaging, phone calls) and alarm clock settings are highly correlated with high stress states. Environmental features like Wi-Fi/Bluetooth signal stability also contribute to classification weights.
- **Local Explanations (LIME)**: Individual user instance predictions show that higher-than-average smartphone app usage times and lower wireless signal ratios push specific records into the High Stress class.

---

## 6. Project Assets Directory

The following deliverables are available in your project directory:
1. **Interactive Notebook**: [`stress_prediction_notebook.ipynb`](file:///c:/Users/DELL/OneDrive/Desktop/R%20and%20D/stress_prediction_notebook.ipynb) (Fully formatted, self-contained)
2. **Google Colab Notebook**: [`Google_Colab_Stress_Prediction_90Percent.ipynb`](file:///c:/Users/DELL/OneDrive/Desktop/R%20and%20D/Google_Colab_Stress_Prediction_90Percent.ipynb) (Colab-ready with split setup cells)
3. **Execution Script**: [`stress_prediction_pipeline_v2.py`](file:///c:/Users/DELL/OneDrive/Desktop/R%20and%20D/stress_prediction_pipeline_v2.py)
4. **Academic Flowchart**: [`pipeline_textbook_flowchart.png`](file:///c:/Users/DELL/OneDrive/Desktop/R%20and%20D/pipeline_textbook_flowchart.png) (Black-and-white flowchart)
5. **Modern Flowchart**: [`pipeline_architecture.png`](file:///c:/Users/DELL/OneDrive/Desktop/R%20and%20D/pipeline_architecture.png)
6. **LIME Local Report**: [`lime_explanation.html`](file:///c:/Users/DELL/OneDrive/Desktop/R%20and%20D/lime_explanation.html)
7. **Serialized Model Package**: `best_stress_model_v2.pkl`
