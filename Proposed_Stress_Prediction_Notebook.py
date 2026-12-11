#!/usr/bin/env python
# coding: utf-8

# # Smartphone-Based Stress Level Prediction Using Optimized Machine Learning and Explainable AI (XAI)
# 
# This notebook contains the complete code for the proposed methodology, removing all algorithms from the base paper and using advanced models like **Stacking Ensemble, Extra Trees, LightGBM, CatBoost, and SVM**.

# In[10]:


get_ipython().system('pip install lime shap catboost lightgbm imbalanced-learn')


# In[11]:


import os
import sys
import time
import pickle
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import zipfile

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.feature_selection import SelectKBest, f_classif, VarianceThreshold
from sklearn.svm import SVC
from sklearn.ensemble import ExtraTreesClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from imblearn.over_sampling import SMOTE
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report

warnings.filterwarnings('ignore')
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [10, 6]
plt.rcParams['font.size'] = 11

try:
    import shap
    from lime import lime_tabular
except ImportError:
    print("Please install shap and lime: !pip install shap lime")


# In[12]:


print("--- Step 1: Loading Dataset ---")

import pandas.core.indexes
sys.modules['pandas.core.indexes.numeric'] = pandas.core.indexes.base
class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == 'pandas.core.indexes.numeric':
            module = 'pandas.core.indexes.base'
            if name in ['Int64Index', 'Float64Index', 'NumericIndex']:
                name = 'Index'
        return super().find_class(module, name)

def auto_extract_zip():
    search_dirs = [os.getcwd(), "/content"]
    for d in search_dirs:
        if not os.path.exists(d):
            continue
        for f in os.listdir(d):
            if f.endswith(".zip"):
                zip_path = os.path.join(d, f)
                print(f"Found zip file {f}, extracting...")
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    zip_ref.extractall(d)

def locate_dataset():
    auto_extract_zip()
    target = "totalMatrix3600_3_selectfeatures.pkl"
    for root, _, files in os.walk(os.getcwd()):
        if target in files:
            return os.path.join(root, target)
    for root, _, files in os.walk("/content"):
        if target in files:
            return os.path.join(root, target)
    return None

data_path = locate_dataset()
if data_path:
    print(f"Found dataset at: {data_path}")
    with open(data_path, 'rb') as f:
        df = SafeUnpickler(f).load()
    print(f"Dataset Loaded Successfully! Shape: {df.shape}")
else:
    print("Error: Dataset not found! Please upload the file.")


# In[13]:


print("--- Step 2: Data Cleaning ---")
users_missing = ['u09', 'u13']
if 'user' in df.columns:
    df = df[~df['user'].isin(users_missing)].copy()
    df = df.drop(columns=['user'])
if 'resp_time' in df.columns:
    df = df.drop(columns=['resp_time'])

df = df.drop_duplicates()

y_raw = df['level'] if 'level' in df.columns else df.iloc[:, -1]
X_raw = df.drop(columns=['level']) if 'level' in df.columns else df.iloc[:, :-1]

y_raw = y_raw - 1 if y_raw.min() == 1 else y_raw
y = y_raw.apply(lambda x: 0 if x <= 2 else 1) 

X_raw = X_raw.loc[:, (X_raw != 0).any(axis=0)]
X_raw = X_raw.dropna(axis=1, how='all')
X_raw = X_raw.fillna(X_raw.median())
print(f"Cleaned Data Shape: {X_raw.shape}")


# In[14]:


print("--- Step 3: Feature Selection ---")
vt = VarianceThreshold(threshold=0.001)
X_vt = vt.fit_transform(X_raw)
selected_indices_vt = vt.get_support(indices=True)
X_vt_df = pd.DataFrame(X_vt, columns=X_raw.columns[selected_indices_vt], index=X_raw.index)

k_best = min(500, X_vt_df.shape[1])
selector = SelectKBest(score_func=f_classif, k=k_best)
X_selected = selector.fit_transform(X_vt_df, y)
selected_indices = selector.get_support(indices=True)
selected_feature_names = X_vt_df.columns[selected_indices].tolist()

X_selected_df = pd.DataFrame(X_selected, columns=selected_feature_names, index=X_raw.index)
print(f"Selected Top {k_best} Features using ANOVA.")


# In[15]:


print("--- Step 4: Feature Engineering ---")
X_engineered = X_selected_df.copy()
app_cols = [col for col in selected_feature_names if 'totalRunning' in col]

if len(app_cols) > 0:
    X_engineered['eng_total_app_usage_time'] = X_selected_df[app_cols].sum(axis=1)
    X_engineered['eng_active_app_count'] = (X_selected_df[app_cols] > 0).sum(axis=1)
    X_engineered['eng_mean_app_usage_time'] = X_selected_df[app_cols].mean(axis=1)

if 'avgLevel_wifi' in X_raw.columns and 'stdLevel_wifi' in X_raw.columns:
    X_engineered['eng_wifi_signal_stability'] = X_raw['avgLevel_wifi'] / (X_raw['stdLevel_wifi'] + 1e-5)
print(f"Feature Engineering Complete. Final Shape: {X_engineered.shape}")


# In[16]:


print("--- Step 5, 6, 7: Train/Test Split, SMOTE, RobustScaler ---")
X_train_raw, X_test_raw, y_train, y_test = train_test_split(X_engineered, y, test_size=0.20, random_state=42, stratify=y)

smote = SMOTE(random_state=42)
X_train_res, y_train_res = smote.fit_resample(X_train_raw, y_train)

scaler = RobustScaler()
X_train_scaled = scaler.fit_transform(X_train_res)
X_test_scaled = scaler.transform(X_test_raw)
print(f"Training Set Shape: {X_train_scaled.shape}, Test Set Shape: {X_test_scaled.shape}")


# ### Proposed Methodology Architectures
# Below are the structural architecture diagrams for each module of the proposed methodology.
# 
# #### 1. Data Preprocessing Module
# ```mermaid
# graph TD
#     A[Raw Dataset] --> B[Data Cleaning & Deduplication]
#     B --> C[Variance Thresholding]
#     C --> D[ANOVA F-Test Feature Selection]
#     D --> E[Feature Engineering]
#     E --> F[Train/Test Split]
#     F --> G[SMOTE Oversampling]
#     G --> H[Robust Scaler]
#     H --> I[Preprocessed Data]
# ```
# 
# #### 2. Stacking Ensemble Model Module
# ```mermaid
# graph TD
#     I[Preprocessed Data] --> G{Base Models}
#     G --> H[CatBoost]
#     G --> J[Extra Trees]
#     G --> K[XGBoost]
#     G --> L[LightGBM]
#     H --> M[Meta-Model: Logistic Regression]
#     J --> M
#     K --> M
#     L --> M
#     M --> N[Final Stress Level Prediction]
# ```
# 
# #### 3. Explainable AI (XAI) Module
# ```mermaid
# graph TD
#     M[Stacking Ensemble Model] --> O[XAI Techniques]
#     O --> P[SHAP: Global & Local Explanations]
#     O --> Q[LIME: Local Explanations]
#     P --> R[Feature Importance & Interpretability]
#     Q --> R
# ```

# In[ ]:


# --- ML Models Training ---
print("--- Step 8: Training Proposed ML Models ---")

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.ensemble import ExtraTreesClassifier, StackingClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
import xgboost as xgb
import lightgbm as lgb
from catboost import CatBoostClassifier

classifiers = {
    'Extra Trees (ET)': ExtraTreesClassifier(n_estimators=300, max_depth=20, random_state=42, n_jobs=-1),
    'Support Vector Machine (SVM)': SVC(kernel='rbf', C=1.5, probability=True, random_state=42),
    'LightGBM (LGB)': lgb.LGBMClassifier(n_estimators=250, learning_rate=0.05, max_depth=8, random_state=42, verbose=-1, n_jobs=-1),
    'CatBoost (CB)': CatBoostClassifier(iterations=350, learning_rate=0.08, depth=8, random_seed=42, verbose=0),
    'XGBoost (XGB)': xgb.XGBClassifier(n_estimators=250, learning_rate=0.05, max_depth=8, random_state=42, eval_metric='logloss', n_jobs=-1),
}

estimators = [
    ('et', ExtraTreesClassifier(n_estimators=200, max_depth=20, random_state=42, n_jobs=-1)),
    ('svm', SVC(kernel='rbf', C=1.5, probability=True, random_state=42)),
    ('lgb', lgb.LGBMClassifier(n_estimators=200, learning_rate=0.08, max_depth=8, random_state=42, verbose=-1, n_jobs=-1)),
    ('xgb', xgb.XGBClassifier(n_estimators=200, learning_rate=0.08, max_depth=8, random_state=42, eval_metric='logloss', n_jobs=-1)),
    ('cb', CatBoostClassifier(iterations=200, learning_rate=0.08, depth=8, random_seed=42, verbose=0))
]

stacking_clf = StackingClassifier(estimators=estimators, final_estimator=LogisticRegression(random_state=42, max_iter=500), cv=5, n_jobs=-1)
classifiers['Stacking Ensemble'] = stacking_clf

model_names = []
accuracies = []
f1_scores = []
precisions = []
recalls = []

for name, clf in classifiers.items():
    clf.fit(X_train_scaled, y_train_res)
    y_pred = clf.predict(X_test_scaled)
    model_names.append(name)
    acc = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
    accuracies.append(acc)
    f1_scores.append(f1)
    precisions.append(precision_score(y_test, y_pred, average='weighted', zero_division=0))
    recalls.append(recall_score(y_test, y_pred, average='weighted', zero_division=0))
    print(f"{name} -> Accuracy: {acc*100:.2f}%, F1-Score: {f1*100:.2f}%")

# --- Generating Ultimate R&D Charts (FIXED) ---
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, roc_curve, auc
import shap

# CLEAN DATA (Remove duplicates caused by running cell multiple times)
df_compare = pd.DataFrame({'Model': model_names, 'Accuracy': accuracies, 'F1-Score': f1_scores, 'Precision': precisions, 'Recall': recalls})
df_compare = df_compare.drop_duplicates(subset=['Model']).reset_index(drop=True)
df_compare = df_compare.sort_values(by='Accuracy', ascending=False)

# 1. Bar Chart (Accuracy Comparison)
plt.figure(figsize=(14, 8))
sns.barplot(x='Model', y='Accuracy', data=df_compare, palette='viridis')
plt.xlabel('Machine Learning Model', fontsize=14)
plt.ylabel('Accuracy Score', fontsize=14)
plt.title('Accuracy Comparison (Bar Chart)', fontsize=18, fontweight='bold')
plt.xticks(rotation=20, ha='right', fontsize=12)
plt.ylim(0, 1.1)
plt.grid(axis='y', linestyle='--', alpha=0.7)
for i, v in enumerate(df_compare['Accuracy']):
    plt.text(i, v + 0.015, f"{v:.4f}", ha='center', fontweight='bold', fontsize=12)
plt.tight_layout()
plt.show()

# 2. F1-Score Progression (Line Chart)
plt.figure(figsize=(14, 8))
plt.plot(df_compare['Model'], df_compare['F1-Score'], marker='s', markersize=12, color='#e74c3c', linewidth=4, linestyle='-.')
plt.fill_between(df_compare['Model'], df_compare['F1-Score'], alpha=0.1, color='#e74c3c')
plt.xlabel('Machine Learning Model', fontsize=14)
plt.ylabel('F1-Score', fontsize=14)
plt.title('F1-Score Progression (Line Chart)', fontsize=18, fontweight='bold')
plt.xticks(rotation=20, ha='right', fontsize=12)
plt.ylim(min(df_compare['F1-Score']) - 0.1, 1.1)
plt.grid(True, linestyle='--', alpha=0.6)
for i, v in enumerate(df_compare['F1-Score']):
    plt.text(i, v + 0.02, f"{v:.4f}", ha='center', fontweight='bold', fontsize=12)
plt.tight_layout()
plt.show()

# 3. Grouped Bar Chart (Accuracy & F1-Score)
fig, ax = plt.subplots(figsize=(14, 8))
x = np.arange(len(df_compare['Model']))
width = 0.35
ax.bar(x - width/2, df_compare['Accuracy'], width, label='Accuracy', color='#3498db')
ax.bar(x + width/2, df_compare['F1-Score'], width, label='F1-Score', color='#2ecc71')
ax.set_ylabel('Score', fontsize=14)
ax.set_title('Stress Level Prediction Model Comparison (3-Hour Dataset)', fontsize=18, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(df_compare['Model'], rotation=20, ha='right', fontsize=12)
ax.legend(loc='lower left', fontsize=12)
plt.ylim(0, 1.2)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

# 4. Confusion Matrix for Best Model
model_to_plot = 'Stacking Ensemble' if 'Stacking Ensemble' in classifiers else list(classifiers.keys())[0]
clf = classifiers[model_to_plot]
y_pred_cm = clf.predict(X_test_scaled)
cm = confusion_matrix(y_test, y_pred_cm)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', annot_kws={'size': 14})
plt.title(f'Confusion Matrix - {model_to_plot}', fontsize=18, fontweight='bold')
plt.xlabel('Predicted', fontsize=14)
plt.ylabel('Actual', fontsize=14)
plt.tight_layout()
plt.show()


# In[20]:


print("--- Step 9: Generating XAI Explanations ---")
try:
    et_model = classifiers["Extra Trees (ET)"]
    explainer = shap.TreeExplainer(et_model)
    shap_val = explainer.shap_values(X_test_scaled[:50])
    shap_val_to_plot = shap_val[1] if isinstance(shap_val, list) else shap_val

    plt.figure(figsize=(14, 8))
    shap.summary_plot(shap_val_to_plot, X_test_scaled[:50], feature_names=X_engineered.columns.tolist(), show=False)
    plt.savefig('shap_summary_plot.png', bbox_inches='tight', dpi=150)
    print("Saved SHAP feature importance plot to 'shap_summary_plot.png'")
    plt.show()
except NameError:
    print("SHAP is not installed, skipping explanation.")

