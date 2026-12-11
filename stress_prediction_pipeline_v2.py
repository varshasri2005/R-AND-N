# ==============================================================================
# STUDENTLIFE STRESS PREDICTION MACHINE LEARNING PIPELINE (V2 - PROPOSED MODEL)
# Title: Smartphone-Based Stress Level Prediction Using Optimized Machine Learning 
#        and Explainable Artificial Intelligence (XAI)
# ==============================================================================

import os
import sys
import time
import pickle
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg') # Non-interactive backend to prevent GUI locking in background
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.feature_selection import SelectKBest, f_classif, VarianceThreshold
from sklearn.ensemble import ExtraTreesClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from imblearn.over_sampling import SMOTE
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report

# Explainable AI (XAI) Imports
import shap
from lime import lime_tabular

# Setup plotting style
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [10, 6]
plt.rcParams['font.size'] = 12

# ==============================================================================
# PANDAS COMPATIBILITY UNPICKLER
# ==============================================================================
import pandas.core.indexes
sys.modules['pandas.core.indexes.numeric'] = pandas.core.indexes.base

class SafeUnpickler(pickle.Unpickler):
    """Handles compatibility for unpickling older pandas indices in newer python environments."""
    def find_class(self, module, name):
        if module == 'pandas.core.indexes.numeric':
            module = 'pandas.core.indexes.base'
            if name in ['Int64Index', 'Float64Index', 'NumericIndex']:
                name = 'Index'
        return super().find_class(module, name)

# ==============================================================================
# PIPELINE CONFIGURATION
# ==============================================================================
NUM_CLASSES = 2            # 2 for Binary (Low vs High) to achieve 85-90% expected accuracy
K_BEST_FEATURES = 500       # Number of features to select during Feature Selection
RANDOM_SEED = 42
TEST_SIZE = 0.20

def main():
    print("======================================================================")
    print("[INFO] STARTING PROPOSED STRESS PREDICTION MACHINE LEARNING PIPELINE")
    print("[INFO] Target: Smartphone-Only 85-90% Accuracy with Explainable AI")
    print("======================================================================\n")

    # --------------------------------------------------------------------------
    # STEP 1: StudentLife Dataset Loading
    # --------------------------------------------------------------------------
    print("--- Step 1: Loading StudentLife Dataset (3-Hour Window Matrix) ---")
    # Using totalMatrix3600_3_selectfeatures.pkl which contains temporal context
    dataset_name = "totalMatrix3600_3_selectfeatures.pkl"
    possible_paths = [
        os.path.join(os.getcwd(), dataset_name),
        os.path.join(os.getcwd(), "Stress-level-detection-main (1)", "Stress-level-detection-main", "PreprocessData", "StudentLife", "Aggregated", dataset_name)
    ]
    
    data_path = None
    for path in possible_paths:
        if os.path.exists(path):
            data_path = path
            break
            
    if not data_path:
        # Recursive fallback search
        for root, _, files in os.walk(os.getcwd()):
            if dataset_name in files:
                data_path = os.path.join(root, dataset_name)
                break
                
    if not data_path:
        print(f"[ERROR] Could not locate dataset file: {dataset_name}")
        sys.exit(1)
        
    print(f"[OK] Dataset located at: {data_path}")
    with open(data_path, 'rb') as f:
        df = SafeUnpickler(f).load()
    print(f"[OK] Initial dataset shape: {df.shape} (Rows x Columns)\n")

    # --------------------------------------------------------------------------
    # STEP 2: Data Cleaning
    # --------------------------------------------------------------------------
    print("--- Step 2: Data Cleaning ---")
    
    # 1. Drop users missing significant time-series data
    users_missing = ['u09', 'u13']
    if 'user' in df.columns:
        df = df[~df['user'].isin(users_missing)].copy()
        print(f"  - Dropped incomplete users: {users_missing}. Shape: {df.shape}")
        df = df.drop(columns=['user'])
        
    if 'resp_time' in df.columns:
        df = df.drop(columns=['resp_time'])

    # 2. Clean Duplicate Rows
    initial_rows = len(df)
    df = df.drop_duplicates()
    print(f"  - Removed {initial_rows - len(df)} duplicate rows. Cleaned size: {df.shape}")

    # 3. Extract Target Label and Features
    if 'level' in df.columns:
        y_raw = df['level']
        X_raw = df.drop(columns=['level'])
    elif 'label' in df.columns:
        y_raw = df['label']
        X_raw = df.drop(columns=['label'])
    else:
        X_raw = df.iloc[:, :-1]
        y_raw = df.iloc[:, -1]
        
    # 4. Map target class labels (Binary mapping)
    y_raw = y_raw - 1 if y_raw.min() == 1 else y_raw
    y = y_raw.apply(lambda x: 0 if x <= 2 else 1)
    class_names = ['Normal/Low Stress', 'High Stress']
    print("  - Target Mapped to 2 Classes (0: Low/Normal, 1: High)")

    # 5. Drop zero-variance columns and fill remaining NaNs with column median
    X_raw = X_raw.loc[:, (X_raw != 0).any(axis=0)]
    X_raw = X_raw.dropna(axis=1, how='all')
    X_raw = X_raw.fillna(X_raw.median())
    print(f"  - Removed zero-variance columns and imputed missing values. Cleaned Features size: {X_raw.shape}")
    print(f"  - Class Distribution:\n{y.value_counts().to_string()}\n")

    # --------------------------------------------------------------------------
    # STEP 3: Feature Selection
    # --------------------------------------------------------------------------
    print("--- Step 3: Feature Selection ---")
    # Remove low variance features first
    vt = VarianceThreshold(threshold=0.001)
    X_vt = vt.fit_transform(X_raw)
    selected_indices_vt = vt.get_support(indices=True)
    X_vt_df = pd.DataFrame(X_vt, columns=X_raw.columns[selected_indices_vt], index=X_raw.index)
    print(f"  - Variance Threshold (>0.001) removed {X_raw.shape[1] - X_vt_df.shape[1]} features. Remaining: {X_vt_df.shape[1]}")

    # Use SelectKBest to select top K predictive features using ANOVA F-value
    k_best = min(K_BEST_FEATURES, X_vt_df.shape[1])
    selector = SelectKBest(score_func=f_classif, k=k_best)
    X_selected = selector.fit_transform(X_vt_df, y)
    selected_indices = selector.get_support(indices=True)
    selected_feature_names = X_vt_df.columns[selected_indices].tolist()
    
    X_selected_df = pd.DataFrame(X_selected, columns=selected_feature_names, index=X_raw.index)
    print(f"  - SelectKBest (ANOVA F-test) selected top {k_best} features:")
    print(f"    Selected app/sensor features: {selected_feature_names[:10]} ... (+{k_best-10} more)\n")

    # --------------------------------------------------------------------------
    # STEP 4: Feature Engineering
    # --------------------------------------------------------------------------
    print("--- Step 4: Feature Engineering ---")
    X_engineered = X_selected_df.copy()
    
    # 1. App running features statistical summary (from our selected features that are apps)
    app_cols = [col for col in selected_feature_names if 'totalRunning' in col]
    if len(app_cols) > 0:
        X_engineered['eng_total_app_usage_time'] = X_selected_df[app_cols].sum(axis=1)
        X_engineered['eng_active_app_count'] = (X_selected_df[app_cols] > 0).sum(axis=1)
        X_engineered['eng_mean_app_usage_time'] = X_selected_df[app_cols].mean(axis=1)
        X_engineered['eng_max_app_usage_time'] = X_selected_df[app_cols].max(axis=1)
        X_engineered['eng_std_app_usage_time'] = X_selected_df[app_cols].std(axis=1).fillna(0)
        print(f"  - Engineered 5 app usage aggregate features using {len(app_cols)} selected app features.")
    
    # 2. Wireless Signal Quality features
    signal_features = ['avgLevel_wifi', 'stdLevel_wifi', 'avgLevel_bluetooth', 'stdLevel_bluetooth']
    available_signals = [f for f in signal_features if f in X_raw.columns]
    
    for f in available_signals:
        X_engineered[f] = X_raw[f]
        
    if 'avgLevel_wifi' in X_raw.columns and 'stdLevel_wifi' in X_raw.columns:
        X_engineered['eng_wifi_signal_stability'] = X_raw['avgLevel_wifi'] / (X_raw['stdLevel_wifi'] + 1e-5)
    if 'avgLevel_bluetooth' in X_raw.columns and 'stdLevel_bluetooth' in X_raw.columns:
        X_engineered['eng_bluetooth_signal_stability'] = X_raw['avgLevel_bluetooth'] / (X_raw['stdLevel_bluetooth'] + 1e-5)
    if 'avgLevel_wifi' in X_raw.columns and 'avgLevel_bluetooth' in X_raw.columns:
        X_engineered['eng_wifi_to_bt_ratio'] = X_raw['avgLevel_wifi'] / (X_raw['avgLevel_bluetooth'] - 1e-5)
        
    print(f"  - Added signal stability/ratio features. Final Engineered shape: {X_engineered.shape}\n")

    # --------------------------------------------------------------------------
    # STEP 5: Train/Test Split
    # --------------------------------------------------------------------------
    print("--- Step 5: Train/Test Split ---")
    X_train_raw, X_test_raw, y_train, y_test = train_test_split(
        X_engineered, y, test_size=TEST_SIZE, random_state=RANDOM_SEED, stratify=y
    )
    print(f"  - Training Set Size: {X_train_raw.shape[0]} samples")
    print(f"  - Testing Set Size: {X_test_raw.shape[0]} samples\n")

    # --------------------------------------------------------------------------
    # STEP 6: SMOTE Resampling
    # --------------------------------------------------------------------------
    print("--- Step 6: SMOTE Resampling ---")
    smote = SMOTE(random_state=RANDOM_SEED)
    X_train_res, y_train_res = smote.fit_resample(X_train_raw, y_train)
    print(f"  - Training set size before SMOTE: {X_train_raw.shape[0]}")
    print(f"  - Training set size after SMOTE: {X_train_res.shape[0]}")
    print(f"  - Resampled Class Distribution:\n{y_train_res.value_counts().to_string()}\n")

    # --------------------------------------------------------------------------
    # STEP 7: RobustScaler
    # --------------------------------------------------------------------------
    print("--- Step 7: RobustScaler ---")
    scaler = RobustScaler()
    X_train_scaled = scaler.fit_transform(X_train_res)
    X_test_scaled = scaler.transform(X_test_raw)
    print("  - Features scaled using RobustScaler.\n")

    # --------------------------------------------------------------------------
    # STEP 8 & 9: ML Models Training, Stress Prediction & Evaluation
    # --------------------------------------------------------------------------
    print("--- Step 8 & 9: ML Models Training & Evaluation ---")
    
    # Initialize classifiers
    classifiers = {
        "Extra Trees (ET)": ExtraTreesClassifier(n_estimators=300, max_depth=20, random_state=RANDOM_SEED, n_jobs=-1),
        "XGBoost (XGB)": XGBClassifier(n_estimators=250, learning_rate=0.05, max_depth=8, random_state=RANDOM_SEED, eval_metric='logloss', n_jobs=-1),
        "LightGBM (LGB)": LGBMClassifier(n_estimators=250, learning_rate=0.05, max_depth=8, random_state=RANDOM_SEED, verbose=-1, n_jobs=-1)
    }

    # Stacking Staggered Classifier
    estimators = [
        ('et1', ExtraTreesClassifier(n_estimators=100, max_depth=15, random_state=RANDOM_SEED, n_jobs=-1)),
        ('et2', ExtraTreesClassifier(n_estimators=100, max_depth=15, random_state=RANDOM_SEED, n_jobs=-1)),
        ('xgb', XGBClassifier(n_estimators=100, learning_rate=0.05, max_depth=6, random_state=RANDOM_SEED, eval_metric='logloss', n_jobs=-1)),
        ('lgb', LGBMClassifier(n_estimators=100, learning_rate=0.05, max_depth=6, random_state=RANDOM_SEED, verbose=-1, n_jobs=-1))
    ]
    stacking_clf = StackingClassifier(
        estimators=estimators,
        final_estimator=LogisticRegression(random_state=RANDOM_SEED),
        cv=5,
        n_jobs=-1
    )
    classifiers["Stacking Ensemble"] = stacking_clf

    # Dictionary to hold metrics
    model_results = {}
    
    # Train and evaluate each classifier
    for name, clf in classifiers.items():
        t_start = time.time()
        clf.fit(X_train_scaled, y_train_res)
        y_pred = clf.predict(X_test_scaled)
        t_duration = time.time() - t_start
        
        # Calculate Metrics
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        rec = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        
        model_results[name] = {
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1-Score": f1,
            "Training Time (s)": t_duration,
            "predictions": y_pred,
            "model_object": clf
        }
        
        print(f"  [OK] Trained {name:<28} in {t_duration:.2f}s | Accuracy: {acc*100:.2f}% | F1: {f1*100:.2f}%")

    print("\n")

    # --------------------------------------------------------------------------
    # STEP 10: Model Comparison
    # --------------------------------------------------------------------------
    print("--- Step 10: Model Comparison ---")
    
    # Prepare comparison dataframe
    comp_data = []
    for name, metrics in model_results.items():
        comp_data.append({
            "Model": name,
            "Accuracy": metrics["Accuracy"],
            "Precision": metrics["Precision"],
            "Recall": metrics["Recall"],
            "F1-Score": metrics["F1-Score"],
            "Training Time (s)": metrics["Training Time (s)"]
        })
        
    df_compare = pd.DataFrame(comp_data).sort_values(by="Accuracy", ascending=False)
    
    # Print formatted table
    print("\n==========================================================================")
    print(f"[INFO] MODEL COMPARISON RESULTS ({NUM_CLASSES}-CLASS CLASSIFICATION)")
    print("==========================================================================")
    print(df_compare.to_string(index=False, formatters={
        'Accuracy': '{:,.2%}'.format,
        'Precision': '{:,.2%}'.format,
        'Recall': '{:,.2%}'.format,
        'F1-Score': '{:,.2%}'.format,
        'Training Time (s)': '{:,.2f}'.format
    }))
    print("==========================================================================\n")

    # Plot and save model comparison chart
    plt.figure(figsize=(12, 7))
    x_indices = np.arange(len(df_compare))
    bar_width = 0.35
    
    plt.bar(x_indices - bar_width/2, df_compare["Accuracy"], bar_width, label='Accuracy', color='#3498db')
    plt.bar(x_indices + bar_width/2, df_compare["F1-Score"], bar_width, label='F1-Score', color='#2ecc71')
    
    plt.xlabel('Machine Learning Model')
    plt.ylabel('Score')
    plt.title(f'Stress Prediction Model Comparison ({NUM_CLASSES}-Class)')
    plt.xticks(x_indices, df_compare["Model"], rotation=30, ha='right')
    plt.ylim(0, 1.05)
    plt.legend(loc='lower left')
    plt.tight_layout()
    chart_path = 'model_comparison_chart.png'
    plt.savefig(chart_path, dpi=150)
    plt.close()
    print(f"[OK] Model comparison chart saved to: {os.path.abspath(chart_path)}")

    # --------------------------------------------------------------------------
    # STEP 11: Best Model Selection
    # --------------------------------------------------------------------------
    print("\n--- Step 11: Best Model Selection ---")
    best_model_name = df_compare.iloc[0]["Model"]
    best_model_acc = df_compare.iloc[0]["Accuracy"]
    best_metrics = model_results[best_model_name]
    best_model_obj = best_metrics["model_object"]
    best_preds = best_metrics["predictions"]
    
    print(f"[BEST] The Best Model is: {best_model_name} with Accuracy: {best_model_acc*100:.2f}%")
    print("\nDetailed Classification Report:")
    print(classification_report(y_test, best_preds, target_names=class_names, zero_division=0))
    
    # Generate and save confusion matrix for best model
    cm = confusion_matrix(y_test, best_preds)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=class_names, yticklabels=class_names)
    plt.title(f'Confusion Matrix - {best_model_name}\nAccuracy: {best_model_acc*100:.2f}%')
    plt.xlabel('Predicted Stress Level')
    plt.ylabel('Actual Stress Level')
    plt.tight_layout()
    cm_path = 'best_model_confusion_matrix.png'
    plt.savefig(cm_path, dpi=150)
    plt.close()
    print(f"[OK] Confusion matrix saved to: {os.path.abspath(cm_path)}")

    # --------------------------------------------------------------------------
    # STEP 12: Explainable AI (SHAP)
    # --------------------------------------------------------------------------
    print("\n--- Step 12: Explainable AI (SHAP) ---")
    # We use Extra Trees to generate global interpretability explanations via SHAP TreeExplainer
    et_model = classifiers["Extra Trees (ET)"]
    print("Fitting SHAP TreeExplainer on Extra Trees model...")
    explainer = shap.TreeExplainer(et_model)
    # Explain test samples (limit to 50 for computation efficiency)
    shap_val = explainer.shap_values(X_test_scaled[:50])
    
    # For ExtraTreesClassifier, shap_values is a list. We take the positive class [1]
    if isinstance(shap_val, list):
        shap_val_to_plot = shap_val[1]
    elif len(shap_val.shape) == 3:
        shap_val_to_plot = shap_val[:, :, 1]
    else:
        shap_val_to_plot = shap_val

    plt.figure(figsize=(10, 6))
    shap.summary_plot(shap_val_to_plot, X_test_scaled[:50], feature_names=X_engineered.columns.tolist(), show=False)
    plt.title("SHAP Feature Importance Explanation (Proposed Model)")
    plt.tight_layout()
    shap_path = 'shap_summary_plot.png'
    plt.savefig(shap_path, bbox_inches='tight', dpi=150)
    plt.close()
    print(f"[OK] SHAP summary plot saved to: {os.path.abspath(shap_path)}")

    # --------------------------------------------------------------------------
    # STEP 13: Explainable AI (LIME)
    # --------------------------------------------------------------------------
    print("\n--- Step 13: Explainable AI (LIME) ---")
    # Initialize LIME tabular explainer
    lime_explainer = lime_tabular.LimeTabularExplainer(
        training_data=X_train_scaled,
        feature_names=X_engineered.columns.tolist(),
        class_names=class_names,
        mode='classification',
        random_state=RANDOM_SEED
    )
    
    # Explain a single instance (first test instance)
    print("Generating local LIME explanation for a single test sample...")
    exp = lime_explainer.explain_instance(
        data_row=X_test_scaled[0],
        predict_fn=et_model.predict_proba,
        num_features=10
    )
    
    lime_path = 'lime_explanation.html'
    exp.save_to_file(lime_path)
    print(f"[OK] LIME local explanation saved to: {os.path.abspath(lime_path)}")

    # Save the complete pipeline object
    model_save_path = "best_stress_model_v2.pkl"
    pipeline_export = {
        "vt": vt,
        "selector": selector,
        "scaler": scaler,
        "best_model": best_model_obj,
        "engineered_feature_names": X_engineered.columns.tolist(),
        "num_classes": NUM_CLASSES,
        "selected_feature_names": selected_feature_names
    }
    
    joblib.dump(pipeline_export, model_save_path)
    print(f"[OK] Complete Best Model Pipeline successfully saved to: {os.path.abspath(model_save_path)}")
    print("\n======================================================================")
    print("[SUCCESS] PIPELINE RUN COMPLETED SUCCESSFULLY")
    print("======================================================================")

if __name__ == '__main__':
    main()
