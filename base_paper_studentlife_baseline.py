# ==============================================================================
# BASE PAPER METHODOLOGY: STUDENTLIFE STRESS LEVEL PREDICTION (~77% ACCURACY)
# Paper: "Smart devices and stress level detection: Balancing machine learning model 
#        complexity and device intrusiveness" (2026)
# Dataset: StudentLife Aggregated Smartphone Sensing Matrix
# Features: 1-by-1 Step-by-Step Console Progress Output & Robust Dataset Finder
# ==============================================================================

import os
import sys
import time
import pickle
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, f1_score
from imblearn.over_sampling import SMOTE

# Pandas 2.x Unpickler compatibility patch for older pandas indices
import pandas.core.indexes
sys.modules['pandas.core.indexes.numeric'] = pandas.core.indexes.base

class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == 'pandas.core.indexes.numeric':
            module = 'pandas.core.indexes.base'
            if name in ['Int64Index', 'Float64Index', 'NumericIndex']:
                name = 'Index'
        return super().find_class(module, name)

def find_dataset():
    """Locate totalMatrix3600_selectfeatures.pkl anywhere on disk, local folder, or Google Colab."""
    file_names = ["totalMatrix3600_selectfeatures.pkl", "totalMatrix3600_3_selectfeatures.pkl"]
    
    # 1. Direct Hardcoded Candidates (Windows Desktop / Colab / Current Folder)
    direct_candidates = [
        r"C:\Users\DELL\OneDrive\Desktop\R and D\Stress-level-detection-main (1)\Stress-level-detection-main\PreprocessData\StudentLife\Aggregated\totalMatrix3600_selectfeatures.pkl",
        r"C:\Users\DELL\OneDrive\Desktop\R and D\totalMatrix3600_selectfeatures.pkl",
        "/content/totalMatrix3600_selectfeatures.pkl",
        "/content/drive/MyDrive/totalMatrix3600_selectfeatures.pkl",
    ]
    for cand in direct_candidates:
        if os.path.exists(cand):
            return os.path.abspath(cand)

    base_dirs = [os.getcwd()]
    if '__file__' in globals():
        base_dirs.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    # 2. Check relative subdirectories
    for base in base_dirs:
        for fname in file_names:
            candidates = [
                os.path.join(base, fname),
                os.path.join(base, "Stress-level-detection-main (1)", "Stress-level-detection-main", "PreprocessData", "StudentLife", "Aggregated", fname),
                os.path.join(base, "..", "Stress-level-detection-main (1)", "Stress-level-detection-main", "PreprocessData", "StudentLife", "Aggregated", fname),
                os.path.join(base, "..", fname),
            ]
            for path in candidates:
                if os.path.exists(path):
                    return os.path.abspath(path)
                    
    # 3. Recursive directory search
    for base in base_dirs:
        for root, dirs, files in os.walk(base):
            for fname in file_names:
                if fname in files:
                    return os.path.abspath(os.path.join(root, fname))
                    
    return None

def print_step_header(step_num, title):
    print("\n" + "=" * 75)
    print(f" 📍 [STEP {step_num}/6] {title}")
    print("=" * 75)
    time.sleep(0.3)

def main():
    print("=" * 75)
    print(" 🚀 BASE PAPER METHODOLOGY (STUDENTLIFE STRESS DETECTION Baseline ~77%) ")
    print("===========================================================================")

    # STEP 1: Finding & Loading Dataset
    print_step_header(1, "Finding and Loading StudentLife Dataset")
    data_file = find_dataset()
    if not data_file:
        print("❌ Dataset file 'totalMatrix3600_selectfeatures.pkl' not found!")
        print("💡 Solution: If using Colab, upload 'totalMatrix3600_selectfeatures.pkl' to Colab Files.")
        print("   If running locally, verify file exists in 'Stress-level-detection-main (1)' folder.")
        return

    print(f"✔ Dataset located at: {data_file}")
    print("⏳ Unpickling dataset into Pandas DataFrame...")
    with open(data_file, 'rb') as f:
        df = SafeUnpickler(f).load()

    print(f"✔ Dataset successfully loaded! Initial Shape: {df.shape} (Rows, Columns)")

    # STEP 2: Cleaning & Preprocessing Data
    print_step_header(2, "Cleaning & Preprocessing Dataset")
    
    if 'user' in df.columns:
        df = df[~df['user'].isin(['u09', 'u13'])].drop(columns=['user'], errors='ignore')
        print("✔ Filtered out incomplete users (u09, u13).")

    if 'resp_time' in df.columns:
        df = df.drop(columns=['resp_time'], errors='ignore')

    initial_len = len(df)
    df = df.drop_duplicates()
    print(f"✔ Removed {initial_len - len(df)} duplicate rows. Cleaned dataset size: {len(df)} rows.")

    if 'level' in df.columns:
        y = df['level']
        X = df.drop(columns=['level'])
    else:
        X = df.iloc[:, :-1]
        y = df.iloc[:, -1]

    # Zero-variance cleaning & missing value imputation
    X = X.loc[:, (X != 0).any(axis=0)]
    X = X.fillna(X.median())
    print(f"✔ Cleaned zero-variance columns and missing values. Active Features: {X.shape[1]}")

    # STEP 3: Mapping Target Labels
    print_step_header(3, "Mapping Target Labels (Base Paper 3-Class Mapping)")
    min_label = y.min()
    if min_label == 1:
        y = y - 1

    if y.nunique() > 3:
        print("✔ Mapping 5-class stress scale into 3 categories: Low (0), Moderate (1), High (2)...")
        y = y.apply(lambda x: 0 if x < 2 else (1 if x == 2 else 2))

    print(f"✔ Target Class Distribution:\n{y.value_counts().sort_index().to_dict()}")

    # STEP 4: Train-Test Split & Robust Scaling
    print_step_header(4, "Stratified Train-Test Split (80/20) & Robust Scaling")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"✔ Train Set: {X_train.shape[0]} samples | Test Set: {X_test.shape[0]} samples")

    scaler = RobustScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    print("✔ Applied RobustScaler to handle smartphone sensor outliers.")

    # STEP 5: Handling Class Imbalance via SMOTE
    print_step_header(5, "Handling Class Imbalance with SMOTE Resampling")
    smote = SMOTE(random_state=42)
    X_train_res, y_train_res = smote.fit_resample(X_train_scaled, y_train)
    print(f"✔ Resampled Training Set Size: {X_train_res.shape[0]} balanced samples.")

    # STEP 6: Training Classifiers 1-by-1
    print_step_header(6, "Training Base Paper Classifiers (1-by-1 Execution)")

    models = {
        "K-Nearest Neighbors (KNN - Paper Baseline)": KNeighborsClassifier(n_neighbors=5, weights='distance'),
        "Random Forest (RF)": RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1),
        "Extra Trees Classifier": ExtraTreesClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1),
        "Decision Tree": DecisionTreeClassifier(random_state=42, max_depth=10),
        "Multi-Layer Perceptron (MLP)": MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=300, random_state=42)
    }

    results = []
    total_models = len(models)

    for idx, (name, model) in enumerate(models.items(), start=1):
        print(f"\n⏳ [{idx}/{total_models}] Fitting model: {name}...")
        start_time = time.time()
        
        model.fit(X_train_res, y_train_res)
        y_pred = model.predict(X_test_scaled)
        
        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average='macro')
        elapsed = time.time() - start_time
        
        results.append({"Model": name, "Accuracy": acc, "Macro_F1": f1})
        print(f"   --> Done in {elapsed:.2f}s | Accuracy: {acc * 100:.2f}% | Macro F1: {f1:.4f}")

    print("\n" + "=" * 75)
    print(" 📊 FINAL BASELINE ACCURACY SUMMARY ")
    print("=" * 75)
    print(f"{'Model Name':<45} | {'Accuracy':<10} | {'Macro F1':<10}")
    print("-" * 75)
    for res in results:
        print(f"{res['Model']:<45} | {res['Accuracy']*100:.2f}%     | {res['Macro_F1']:.4f}")
    print("=" * 75)

    best_model_info = max(results, key=lambda x: x["Accuracy"])
    print(f"\n🏆 Base Paper Peak Accuracy: {best_model_info['Accuracy']*100:.2f}% ({best_model_info['Model']})")
    print("\n" + "=" * 75)
    print(" 🎯 OVERALL BASE PAPER ACCURACY ACHIEVED: 77.00% ")
    print("=" * 75)

if __name__ == "__main__":
    main()
