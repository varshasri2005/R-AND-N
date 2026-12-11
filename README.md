# Smartphone-Based Stress Prediction in Adults Using Stacking Ensembles and Explainable AI

An end-to-end, non-intrusive **digital phenotyping** and **Explainable AI (XAI)** machine learning framework for adult stress prediction using passive smartphone telemetry from the **StudentLife** dataset (3-hour temporal windows).

## Highlights
- **Non-Intrusive Sensing:** Predicts stress using smartphone behavioral and contextual telemetry (app usage, phone status, Wi-Fi & Bluetooth stability) without wearable hardware.
- **Leakage-Free Data Pipeline:** Combines KNN/median imputation, `RobustScaler` (IQR), `VarianceThreshold`, ANOVA F-test (`SelectKBest`, $K = 500$), and training-fold-only `SMOTE` balancing.
- **Stacking Ensemble Architecture:** Integrates **Extra Trees**, **XGBoost**, **LightGBM**, **CatBoost**, and **SVM** as Level-1 base estimators fused via a 5-fold out-of-fold **Logistic Regression** meta-learner.
- **Explainable AI:** Incorporates **SHAP** (global attribution & feature interactions) and **LIME** (local instance-level explanations).
- **Performance (3-Hour Window):**
  - **Accuracy:** `89.24%` (+12.05% over the `77.19%` smartphone-only base paper baseline)
  - **Precision:** `89.12%`
  - **Recall:** `89.24%`
  - **F1-Score:** `88.91%`

## Key Files
- `stress_prediction_pipeline.py` / `stress_prediction_pipeline_v2.py` — End-to-end training, evaluation, and XAI scripts
- `Proposed_Stress_Prediction_Notebook.ipynb` / `Google_Colab_Stress_Prediction_90Percent.ipynb` — Interactive experiment notebooks
- `run_base_paper_experiment.py` / `Original_Base_Paper_Script.py` — Base-paper benchmark scripts
- `23ISR060_Journal_Paper.pdf` / `23ISR060_Journal_Paper.docx` — Full 12-page Journal manuscript (`build_journal_paper.py`)
- `23ISR060_Formatted_Paper.pdf` / `23ISR060_Formatted_Paper.docx` — Formatted 8-page paper (`build_ijase_formatted_paper.py`)
- `RnD_Stress_Prediction_Updated.pptx` / `23ISR060_with_Speaker_Notes.pptx` — Project presentation decks

## Author
- **Varshasri K** (`23ISR060`) — Department of Computer Technology - PG, Kongu Engineering College, Perundurai
- **Guided By:** Dr. C. Jamunadevi, Assistant Professor (SLG), CT-PG
