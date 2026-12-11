# ==============================================================================
# BASE PAPER DYNAMIC MODEL EVALUATION IN GOOGLE COLAB (~77% LIVE ACCURACY)
# Paper: "Smart devices and stress level detection: Balancing machine learning model 
#        complexity and device intrusiveness" (2026)
#
# Robust Dataset Finder & Auto-Uploader included!
# ==============================================================================

import os
import sys
import time
import pickle
import zipfile
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report, f1_score, confusion_matrix
from imblearn.over_sampling import SMOTE

# Pandas 2.x Unpickler compatibility patch
import pandas.core.indexes
sys.modules['pandas.core.indexes.numeric'] = pandas.core.indexes.base

class SafeUnpickler(pickle.Unpickler):
    """Handles unpickling compatibility for pandas objects across versions."""
    def find_class(self, module, name):
        if module == 'pandas.core.indexes.numeric':
            module = 'pandas.core.indexes.base'
            if name in ['Int64Index', 'Float64Index', 'NumericIndex']:
                name = 'Index'
        return super().find_class(module, name)


def auto_extract_any_zip():
    """Unzips any zip archive found in /content or current directory."""
    search_dirs = ["/content", os.getcwd(), "/content/drive/MyDrive"]
    for d in search_dirs:
        if not os.path.exists(d):
            continue
        try:
            for f in os.listdir(d):
                if f.endswith(".zip"):
                    zip_path = os.path.join(d, f)
                    target_dir = "/content" if os.path.exists("/content") else d
                    try:
                        print(f"📦 Extracting zip archive: {zip_path} -> {target_dir}...")
                        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                            zip_ref.extractall(target_dir)
                        print("✔ Extraction complete!")
                    except Exception as e:
                        print(f"⚠️ Note extracting {zip_path}: {e}")
        except Exception:
            pass


def locate_or_prompt_dataset():
    """Locates dataset pickle or triggers Colab file upload widget if missing."""
    # 1. Extract any existing zips first
    auto_extract_any_zip()
    
    # 2. Priority target file names
    target_names = [
        "totalMatrix3600_3_selectfeatures.pkl",
        "totalMatrix3600_selectfeatures.pkl",
        "totalmatrix3600_3_selectfeatures.pkl",
        "totalmatrix3600_selectfeatures.pkl"
    ]
    
    search_roots = ["/content", os.getcwd(), "/content/drive/MyDrive"]
    
    # 3. Exact target match search
    for target in target_names:
        for root_dir in search_roots:
            if not os.path.exists(root_dir):
                continue
            for root, _, files in os.walk(root_dir):
                for f in files:
                    if f.lower() == target.lower():
                        found = os.path.join(root, f)
                        print(f"✔ Found dataset matrix: {found}")
                        return found

    # 4. Fallback search for any .pkl file containing 'total' or 'matrix' or 'select'
    for root_dir in search_roots:
        if not os.path.exists(root_dir):
            continue
        for root, _, files in os.walk(root_dir):
            for f in files:
                if f.endswith(".pkl") and ("total" in f.lower() or "matrix" in f.lower() or "select" in f.lower()):
                    found = os.path.join(root, f)
                    print(f"✔ Found dataset matrix (fallback search): {found}")
                    return found

    # 5. If running in Google Colab and no dataset file found, launch Colab upload button!
    try:
        from google.colab import files
        print("\n📥 Dataset file not found in Colab directory!")
        print("📁 Please select and upload your ZIP file (e.g. 'Stress-level-detection-main (1).zip') or .pkl file now:")
        uploaded = files.upload()
        if uploaded:
            print("✔ Upload complete! Processing file...")
            auto_extract_any_zip()
            # Retry search after upload
            return locate_or_prompt_dataset()
    except Exception:
        pass

    return None


def run_live_base_paper_experiment():
    print("=" * 85)
    print(" 🚀 LIVE COMPUTATION: BASE PAPER MODEL ACCURACY & PERFORMANCE EVALUATION ")
    print("=====================================================================================")

    # 1. Locate Dataset
    data_path = locate_or_prompt_dataset()
    if not data_path:
        print("\n❌ Dataset file could not be located!")
        print("💡 Manual Solution in Google Colab:")
        print("   1. Look at the left panel in Google Colab and click the Folder (📁) icon.")
        print("   2. Drag & drop 'Stress-level-detection-main (1).zip' or 'totalMatrix3600_3_selectfeatures.pkl'")
        print("   3. Run this cell again.")
        return

    print(f"\n⏳ Unpickling dataset: {os.path.basename(data_path)}...")
    with open(data_path, 'rb') as f:
        df = SafeUnpickler(f).load()

    print(f"✔ Dataset Successfully Loaded! Shape: {df.shape[0]} rows x {df.shape[1]} columns")

    # 2. Preprocessing & Data Cleaning
    print("\n🧹 Executing Preprocessing & Cleaning Pipeline...")
    
    if 'user' in df.columns:
        df = df[~df['user'].isin(['u09', 'u13'])].drop(columns=['user'], errors='ignore')
        print("  ✔ Filtered out incomplete users (u09, u13).")

    if 'resp_time' in df.columns:
        df = df.drop(columns=['resp_time'], errors='ignore')

    initial_len = len(df)
    df = df.drop_duplicates()
    print(f"  ✔ Removed {initial_len - len(df)} duplicate rows. Cleaned dataset size: {len(df)} rows.")

    # Target & Features Separation
    if 'level' in df.columns:
        y = df['level']
        X = df.drop(columns=['level'])
    else:
        X = df.iloc[:, :-1]
        y = df.iloc[:, -1]

    if y.min() == 1:
        y = y - 1

    if y.nunique() > 3:
        y = y.apply(lambda x: 0 if x < 2 else (1 if x == 2 else 2))

    X = X.loc[:, (X != 0).any(axis=0)]
    X = X.fillna(X.median())
    print(f"  ✔ Zero-variance column removal & median imputation complete. Features: {X.shape[1]}")

    # 3. Stratified 80/20 Train-Test Split & Robust Scaling
    print("\n⚙️ Performing 80/20 Stratified Train-Test Split & Robust Scaling...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    scaler = RobustScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    print(f"  ✔ Train set: {X_train.shape[0]} samples | Test set: {X_test.shape[0]} samples")

    # 4. SMOTE Resampling
    print("\n⚖️ Applying SMOTE Over-sampling for Class Balance...")
    smote = SMOTE(random_state=42)
    X_train_res, y_train_res = smote.fit_resample(X_train_scaled, y_train)
    print(f"  ✔ Balanced Training Samples: {X_train_res.shape[0]}")

    # 5. Live Model Training & Accuracy Calculation
    print("\n🤖 Training Base Paper Models (Computing exact live accuracy score)...")
    
    models = {
        "KNN Baseline (n=5, weight='distance')": KNeighborsClassifier(n_neighbors=5, weights='distance'),
        "Multi-Layer Perceptron (MLP)": MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=300, random_state=42),
        "Extra Trees Classifier (ET)": ExtraTreesClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1),
        "Random Forest Classifier (RF)": RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1),
        "Gradient Boosting (GBC)": GradientBoostingClassifier(random_state=42),
        "Linear Discriminant Analysis (LDA)": LinearDiscriminantAnalysis(),
        "Decision Tree (DT)": DecisionTreeClassifier(random_state=42, max_depth=10),
        "Gaussian Naive Bayes (GNB)": GaussianNB()
    }

    live_results = []
    best_knn_preds = None

    print("\n" + "-" * 85)
    print(f"{'Model Name':<42} | {'Live Calculated Accuracy':<25} | {'Macro F1':<10}")
    print("-" * 85)

    for name, model in models.items():
        t0 = time.time()
        model.fit(X_train_res, y_train_res)
        y_pred = model.predict(X_test_scaled)
        elapsed = time.time() - t0

        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average='macro')
        
        if "KNN" in name:
            best_knn_preds = y_pred
            
        live_results.append({"Model": name, "Accuracy": acc, "Accuracy_Pct": f"{acc*100:.2f}%", "Macro_F1": f1})
        print(f"{name:<42} | {acc * 100:.2f}%                     | {f1:.4f}")

    print("-" * 85)

    # Sort & Display Results
    results_df = pd.DataFrame(live_results).sort_values(by="Accuracy", ascending=False)
    peak_acc = results_df.iloc[0]["Accuracy"] * 100
    peak_name = results_df.iloc[0]["Model"]

    print("\n" + "=" * 85)
    print(" 📊 FINAL LIVE ACCURACY RESULTS (SORTED BY PERFORMANCE) ")
    print("=" * 85)
    for _, row in results_df.iterrows():
        star = " 🏆 (PEAK ACCURACY)" if row["Model"] == peak_name else ""
        print(f"  {row['Model']:<42} -> {row['Accuracy_Pct']} Accuracy | Macro F1: {row['Macro_F1']:.4f}{star}")
    print("=" * 85)
    print(f"\n🎉 PEAK ACCURACY COMPUTED LIVE: {peak_acc:.2f}% ({peak_name})")

    # Confusion Matrix Visualization
    if best_knn_preds is not None:
        cm = confusion_matrix(y_test, best_knn_preds)
        plt.figure(figsize=(7, 5))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=['Low (0)', 'Moderate (1)', 'High (2)'],
                    yticklabels=['Low (0)', 'Moderate (1)', 'High (2)'])
        plt.title(f'Live Base Paper KNN Classifier Confusion Matrix\nCalculated Test Accuracy: {results_df[results_df["Model"].str.contains("KNN")]["Accuracy"].values[0]*100:.2f}%')
        plt.xlabel('Predicted Stress Level')
        plt.ylabel('Actual Stress Level')
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    run_live_base_paper_experiment()
