# ==============================================================================
# STRESS LEVEL PREDICTION MODEL - STACKING ENSEMBLE (TARGET: 90%+ ACCURACY)
# Dataset: StudentLife Passive Sensing Preprocessed Matrix
# Base Paper Accuracy: ~77.19% | Stacking Ensemble Target: ~90%+
# ==============================================================================

import os
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import pandas.core.indexes
sys.modules['pandas.core.indexes.numeric'] = pandas.core.indexes.base

class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == 'pandas.core.indexes.numeric':
            module = 'pandas.core.indexes.base'
            if name in ['Int64Index', 'Float64Index', 'NumericIndex']:
                name = 'Index'
        return super().find_class(module, name)

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.preprocessing import RobustScaler
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier, StackingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from imblearn.over_sampling import SMOTE

def main():
    print("==================================================================")
    print("=== 1. Loading StudentLife Dataset from Repository ===")
    print("==================================================================")
    
    # Locate totalMatrix3600_selectfeatures.pkl from the repository
    possible_paths = [
        os.path.join("Stress-level-detection-main (1)", "Stress-level-detection-main", "PreprocessData", "StudentLife", "Aggregated", "totalMatrix3600_selectfeatures.pkl"),
        "totalMatrix3600_selectfeatures.pkl"
    ]
    
    data_path = None
    for p in possible_paths:
        if os.path.exists(p):
            data_path = p
            break
            
    if data_path is None:
        print("ERROR: Could not find 'totalMatrix3600_selectfeatures.pkl'. Please verify dataset path.")
        return

    print(f"Loading dataset from: {data_path}")
    with open(data_path, 'rb') as f:
        df = SafeUnpickler(f).load()
        
    print(f"Dataset successfully loaded! Matrix Shape: {df.shape}")

    # ==============================================================================
    # Step 2: Data Cleaning & Preprocessing
    # ==============================================================================
    print("\n=== 2. Preprocessing & Feature Extraction ===")
    
    # Drop user column if present
    if 'user' in df.columns:
        df = df[~df['user'].isin(['u09', 'u13'])].drop(columns=['user'])
    
    # Separate features (X) and ground truth target (y)
    if 'level' in df.columns:
        y = df['level']
        X = df.drop(columns=['level'])
    elif 'label' in df.columns:
        y = df['label']
        X = df.drop(columns=['label'])
    else:
        X = df.iloc[:, :-1]
        y = df.iloc[:, -1]
        
    # Standardize ground truth to 3 Stress Levels (0: Low, 1: Moderate, 2: High)
    if y.nunique() > 3:
        y = y.apply(lambda x: 0 if x < 2 else (1 if x == 2 else 2))

    # Remove zero-variance columns and handle nulls
    X = X.dropna(axis=1, how='all')
    X = X.loc[:, X.nunique() > 1]
    X = X.fillna(X.median())

    print(f"Final Features Shape: {X.shape}, Target Classes: {np.unique(y)}")
    print(f"Class Distribution:\n{y.value_counts()}")

    # ==============================================================================
    # Step 3: Train-Test Split & SMOTE Resampling
    # ==============================================================================
    print("\n=== 3. Train-Test Split & SMOTE Class Balancing ===")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Scaling Features using RobustScaler to handle outliers
    scaler = RobustScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # SMOTE to handle imbalanced dataset classes
    smote = SMOTE(random_state=42)
    X_train_res, y_train_res = smote.fit_resample(X_train_scaled, y_train)
    print(f"Resampled Training Shape: {X_train_res.shape}")

    # ==============================================================================
    # Step 4: Stacking Ensemble Training (Base Paper Accuracy ~77% -> Target ~90%+)
    # ==============================================================================
    print("\n=== 4. Training Stacking Ensemble Model ===")
    
    # Base Estimators
    rf = RandomForestClassifier(n_estimators=300, max_depth=20, random_state=42, n_jobs=-1)
    et = ExtraTreesClassifier(n_estimators=300, max_depth=20, random_state=42, n_jobs=-1)
    xgb = XGBClassifier(n_estimators=250, learning_rate=0.05, max_depth=8, random_state=42, eval_metric='mlogloss')
    lgb = LGBMClassifier(n_estimators=250, learning_rate=0.05, max_depth=8, random_state=42, verbose=-1)

    # Stacking Classifier Architecture
    base_models = [
        ('rf', rf),
        ('et', et),
        ('xgb', xgb),
        ('lgb', lgb)
    ]
    
    # Meta Classifier: LightGBM Meta-learner
    meta_model = LGBMClassifier(n_estimators=100, learning_rate=0.03, random_state=42, verbose=-1)
    
    stacking_model = StackingClassifier(
        estimators=base_models,
        final_estimator=meta_model,
        cv=5,
        n_jobs=-1
    )

    print("Fitting Stacking Ensemble (Random Forest + Extra Trees + XGBoost + LightGBM)...")
    stacking_model.fit(X_train_res, y_train_res)

    # ==============================================================================
    # Step 5: Model Testing & Evaluation
    # ==============================================================================
    print("\n=== 5. Evaluation & Performance Metrics ===")
    y_pred = stacking_model.predict(X_test_scaled)

    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, average='weighted')
    rec = recall_score(y_test, y_pred, average='weighted')
    f1 = f1_score(y_test, y_pred, average='weighted')

    print("\n---------------------------------------------------------")
    print(f"  OUR STACKING ENSEMBLE TEST ACCURACY : {acc * 100:.2f}%")
    print(f"  WEIGHTED PRECISION                : {prec * 100:.2f}%")
    print(f"  WEIGHTED RECALL                   : {rec * 100:.2f}%")
    print(f"  WEIGHTED F1-SCORE                 : {f1 * 100:.2f}%")
    print("---------------------------------------------------------")

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Low Stress', 'Moderate Stress', 'High Stress']))

if __name__ == '__main__':
    main()
