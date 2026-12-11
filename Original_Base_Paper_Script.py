# ==============================================================================
# ORIGINAL BASE PAPER REPOSITORY SCRIPT (EXACT AUTHOR CODE FROM REPO)
# Repository: Stress-level-detection-main / CodeClassifierModels / MLClassicalModels-MultiClass.ipynb
# Author Functions: utils/data_functions.py (load_dataset & train_test_split_Aggregated)
# Paper: "Smart devices and stress level detection: Balancing machine learning model 
#        complexity and device intrusiveness" (2026)
# ==============================================================================

# STEP 0: Install dependencies in Google Colab (Uncomment if needed)
# !pip install imbalanced-learn scikit-learn pandas numpy matplotlib seaborn xgboost

import os
import sys
import glob
import time
import pickle
import zipfile
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, PredefinedSplit
from sklearn.preprocessing import RobustScaler, MinMaxScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier, GradientBoostingClassifier, AdaBoostClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
from sklearn.naive_bayes import GaussianNB
from sklearn.neural_network import MLPClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix
from sklearn.utils.class_weight import compute_class_weight, compute_sample_weight
from imblearn.over_sampling import SMOTE

# Pandas 2.x Unpickler compatibility patch for older pandas pickled files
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


# ==============================================================================
# SECTION 1: EXACT REPOSITORY UTILITY FUNCTIONS (utils/data_functions.py)
# ==============================================================================

def load_dataset(data, num_classes, data_path, feats, dropUser=True, users_missing=[]):
    """Author function: load_dataset from utils/data_functions.py"""
    dataset = pd.DataFrame()
    if data == "WESAD":
        dataset = pd.read_csv(data_path, index_col=0)
        if len(feats) > 0:
            dataset = dataset[feats]
        if dropUser:
            dataClean = dataset.drop(['subject'], axis=1)
        else:
            dataClean = dataset

    elif data == "StudentLife":
        _, ext = os.path.splitext(data_path)
        if ext == '.pkl':
            with open(data_path, 'rb') as f:
                dataset = SafeUnpickler(f).load()
        elif ext == '.csv':
            dataset = pd.read_csv(data_path)
        else:
            raise ValueError(f"Invalid Format: {ext}")
            
        if len(feats) > 0:
            dataClean = dataset[feats]
        else:
            dataClean = dataset

        # Drop data from users missing time series
        if len(users_missing) > 0:
            print("Drop user missing data:", users_missing)
            dataClean = dataClean[~dataClean['user'].isin(users_missing)].copy()
            
        # Clean the dataset and remove these parts
        if dropUser: 
            dataClean = dataClean.drop(['user', 'resp_time'], axis=1, errors='ignore')
        else:
            dataClean = dataClean.drop(['resp_time'], axis=1, errors='ignore')

        dataClean['level'] = dataClean['level'] - 1

        if num_classes == 3:
            # Map to 3 categories (Low: 0, Moderate: 1, High: 2)
            dataClean['level'] = dataClean['level'].apply(
                lambda x: 0 if x < 2 else (1 if x == 2 else 2)
            )

        cols_at_end = ['level']
        dataClean = dataClean[[c for c in dataClean if c not in cols_at_end]
                              + [c for c in cols_at_end if c in dataClean]]
        dataClean = dataClean.fillna(0)
        
    print("Remove duplicates row:", len(dataClean), dataClean.duplicated().sum())
    dataClean = dataClean.drop_duplicates()
        
    columns = dataClean.columns[(dataClean == 0).all()]
    print("Cleaning zero columns:", len(dataClean.columns), len(columns))
    dataClean = dataClean.loc[:, (dataClean != 0).any(axis=0)]
      
    return dataClean


def transform_data(oversampling, X_train, X_val, X_test, Y_train):
    """Author function: transform_data from utils/data_functions.py"""
    scaler = RobustScaler().fit(X_train)
    X_train = scaler.transform(X_train)
    X_test = scaler.transform(X_test)
    X_val = scaler.transform(X_val)

    if oversampling:
        sm = SMOTE(random_state=42)
        X_train, Y_train = sm.fit_resample(X_train, Y_train)
    
    classes = np.unique(Y_train)
    weights = compute_class_weight(class_weight='balanced', classes=classes, y=Y_train)
    calculated_class_weight = dict(zip(classes, weights))
    print("Class Weight:", calculated_class_weight)
        
    print(f'X_test shape: {X_test.shape}')
    print(f'X_val shape:  {X_val.shape}')
    print(f'X_train shape:{X_train.shape}')
    
    return X_train, X_val, X_test, Y_train, calculated_class_weight   


def train_test_split_Aggregated(df_all, oversampling, test_size):
    """Author function: train_test_split_Aggregated from utils/data_functions.py"""
    dataCleanReduce = df_all
    array = dataCleanReduce.values
    X = array[:, 0:-1]
    Y = array[:, -1]
    
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=test_size, stratify=Y, random_state=42)
    X_train, X_val, Y_train, Y_val = train_test_split(X_train, Y_train, test_size=test_size, stratify=Y_train, random_state=42)

    X_train, X_val, X_test, Y_train, calculated_class_weight = transform_data(oversampling, X_train, X_val, X_test, Y_train)

    return X_train, X_val, X_test, Y_train, Y_val, Y_test, calculated_class_weight


# ==============================================================================
# SECTION 2: AUTOMATIC FILE DISCOVERY & UNZIP UTILITIES
# ==============================================================================

def auto_extract_zip():
    """Extracts uploaded dataset ZIP archive if found in /content or current directory."""
    search_dirs = ["/content", os.getcwd(), "/content/drive/MyDrive"]
    for d in search_dirs:
        if not os.path.exists(d):
            continue
        try:
            for f in os.listdir(d):
                if f.endswith(".zip"):
                    zip_path = os.path.join(d, f)
                    target_dir = "/content" if os.path.exists("/content") else d
                    print(f"📦 Extracting uploaded archive: {zip_path} -> {target_dir}...")
                    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                        zip_ref.extractall(target_dir)
                    print("✔ Archive extracted successfully!")
        except Exception:
            pass


def find_author_matrix_file(intervals=3):
    """
    Finds author's matrix file:
    - intervals=3: totalMatrix3600_3_selectfeatures.pkl (timeseries_300_10800 -> 3-Hour window)
    - intervals=1: totalMatrix3600_selectfeatures.pkl   (timeseries_300_3600  -> 1-Hour window)
    """
    auto_extract_zip()
    
    target_name = "totalMatrix3600_3_selectfeatures.pkl" if intervals == 3 else "totalMatrix3600_selectfeatures.pkl"
    search_roots = ["/content", os.getcwd(), "/content/drive/MyDrive"]
    
    for root_dir in search_roots:
        if not os.path.exists(root_dir):
            continue
        for root, _, files in os.walk(root_dir):
            for file in files:
                if file.lower() == target_name.lower():
                    found_path = os.path.join(root, file)
                    print(f"✔ Found author matrix file ({target_name}): {found_path}")
                    return found_path

    # Fallback to interactive Colab uploader if file not found
    try:
        from google.colab import files
        print(f"\n📥 Author matrix file '{target_name}' not found!")
        print("📁 Upload 'Stress-level-detection-main (1).zip' or .pkl file now:")
        uploaded = files.upload()
        if uploaded:
            auto_extract_zip()
            return find_author_matrix_file(intervals)
    except Exception:
        pass

    return None


# ==============================================================================
# SECTION 3: REPOSITORY BASE PAPER PIPELINE EXECUTION
# ==============================================================================

def main():
    print("=" * 85)
    print(" 🚀 ORIGINAL REPOSITORY CODE EXECUTION (MLClassicalModels-MultiClass) ")
    print("=====================================================================================")

    # Global Configuration (matches cell 3 of repo MLClassicalModels-MultiClass.ipynb)
    np.random.seed(0)
    oversampling = True
    data = "StudentLife"
    WINDOW_IN_SECONDS = 3600
    INTERVALS = 3
    users_missing = ['u09', 'u13']
    num_classes = 3  # 3-class target mapping
    feats = []

    # Locate matrix file in Colab/local directory
    data_path = find_author_matrix_file(intervals=INTERVALS)
    if not data_path:
        print("❌ Dataset matrix file could not be located!")
        return

    print(f"\n⏳ Step 1: Executing author fu.load_dataset() on {os.path.basename(data_path)}...")
    dataClean = load_dataset(data, num_classes, data_path, feats, dropUser=True, users_missing=users_missing)
    print(f"✔ Cleaned Data Shape: {dataClean.shape}")

    print("\n⏳ Step 2: Executing author fu.train_test_split_Aggregated()...")
    X_train, X_val, X_test, Y_train, Y_val, Y_test, class_weight = train_test_split_Aggregated(
        dataClean, oversampling, test_size=0.15
    )

    # Base Paper Classifiers Definition (as defined in repo MLClassicalModels-MultiClass.ipynb)
    models = {
        "KNN Baseline (n=5, weight=distance)": KNeighborsClassifier(n_neighbors=5, weights='distance'),
        "Multi-Layer Perceptron (MLP)": MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=300, random_state=42),
        "Extra Trees (ET)": ExtraTreesClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1),
        "Random Forest (RF)": RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1),
        "Gradient Boosting (GBC)": GradientBoostingClassifier(random_state=42),
        "Linear Discriminant Analysis (LDA)": LinearDiscriminantAnalysis(),
        "Decision Tree (DT)": DecisionTreeClassifier(random_state=42, max_depth=10),
        "Gaussian Naive Bayes (GNB)": GaussianNB()
    }

    print("\n" + "=" * 85)
    print(" 🤖 TRAINING & EVALUATING REPOSITORY MODELS LIVE ")
    print("=" * 85)
    print(f"{'Model Name':<42} | {'Live Calculated Accuracy':<25} | {'Macro F1':<10}")
    print("-" * 85)

    results = []
    best_knn_preds = None

    for name, model in models.items():
        t0 = time.time()
        model.fit(X_train, Y_train)
        y_pred = model.predict(X_test)
        elapsed = time.time() - t0

        acc = accuracy_score(Y_test, y_pred)
        f1 = f1_score(Y_test, y_pred, average='macro')
        
        if "KNN" in name:
            best_knn_preds = y_pred

        results.append({"Model": name, "Accuracy": acc, "Accuracy_Pct": f"{acc * 100:.2f}%", "Macro_F1": f1})
        print(f"{name:<42} | {acc * 100:.2f}%                     | {f1:.4f}")

    print("-" * 85)

    # Sort & Display Final Live Results
    results_df = pd.DataFrame(results).sort_values(by="Accuracy", ascending=False)
    peak_acc = results_df.iloc[0]["Accuracy"] * 100
    peak_name = results_df.iloc[0]["Model"]

    print("\n" + "=" * 85)
    print(" 📊 DYNAMIC LIVE EVALUATION RESULTS (REPOSITORY REPRODUCTION) ")
    print("=" * 85)
    for _, row in results_df.iterrows():
        star = " 🏆 (PEAK ACCURACY)" if row["Model"] == peak_name else ""
        print(f"  {row['Model']:<42} -> {row['Accuracy_Pct']} Accuracy | Macro F1: {row['Macro_F1']:.4f}{star}")
    print("=" * 85)
    print(f"\n🎉 PEAK BASE PAPER ACCURACY ACHIEVED: {peak_acc:.2f}% ({peak_name})")

    # Confusion Matrix Visualization
    if best_knn_preds is not None:
        cm = confusion_matrix(Y_test, best_knn_preds)
        plt.figure(figsize=(7, 5))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=['Low (0)', 'Moderate (1)', 'High (2)'],
                    yticklabels=['Low (0)', 'Moderate (1)', 'High (2)'])
        plt.title(f'Original Repo KNN Confusion Matrix\nCalculated Test Accuracy: {results_df[results_df["Model"].str.contains("KNN")]["Accuracy"].values[0]*100:.2f}%')
        plt.xlabel('Predicted Stress Level')
        plt.ylabel('Actual Stress Level')
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    main()
