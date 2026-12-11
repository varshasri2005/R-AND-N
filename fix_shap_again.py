import json

notebook_path = r"c:\Users\DELL\OneDrive\Desktop\R and D\Proposed_Stress_Prediction_Notebook.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

new_cell_code = [
    "# --- Generating User Requested Charts (Bar, Confusion Matrix, SHAP) ---\n",
    "import numpy as np\n",
    "import pandas as pd\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "import shap\n",
    "from sklearn.metrics import confusion_matrix\n",
    "\n",
    "# Ensure model is trained (using Random Forest as requested in the charts)\n",
    "if 'Random Forest' in classifiers:\n",
    "    rf_model = classifiers['Random Forest']\n",
    "    \n",
    "    # 1. Grouped Bar Chart: Accuracy vs F1-Score\n",
    "    df_compare = pd.DataFrame({\n",
    "        'Model': model_names,\n",
    "        'Accuracy': accuracies,\n",
    "        'F1-Score': f1_scores\n",
    "    })\n",
    "    fig, ax = plt.subplots(figsize=(12, 6))\n",
    "    x = np.arange(len(df_compare['Model']))\n",
    "    width = 0.35\n",
    "    rects1 = ax.bar(x - width/2, df_compare['Accuracy'], width, label='Accuracy', color='#3498db')\n",
    "    rects2 = ax.bar(x + width/2, df_compare['F1-Score'], width, label='F1-Score', color='#2ecc71')\n",
    "    ax.set_ylabel('Score')\n",
    "    ax.set_title('Stress Level Prediction Model Comparison (3-Hour Dataset)')\n",
    "    ax.set_xticks(x)\n",
    "    ax.set_xticklabels(df_compare['Model'], rotation=45, ha='right')\n",
    "    ax.legend(loc='lower left')\n",
    "    plt.ylim(0, 1.1)\n",
    "    plt.grid(axis='y', linestyle='--', alpha=0.7)\n",
    "    plt.tight_layout()\n",
    "    plt.show()\n",
    "    \n",
    "    # 2. Confusion Matrix for Random Forest\n",
    "    y_pred_rf = rf_model.predict(X_test_scaled)\n",
    "    cm = confusion_matrix(y_test, y_pred_rf)\n",
    "    plt.figure(figsize=(8, 6))\n",
    "    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')\n",
    "    plt.title('Confusion Matrix - Random Forest (RF)')\n",
    "    plt.xlabel('Predicted')\n",
    "    plt.ylabel('Actual')\n",
    "    plt.xticks(ticks=[0.5, 1.5], labels=['Normal/Low Stress', 'High Stress'])\n",
    "    plt.yticks(ticks=[0.5, 1.5], labels=['Normal/Low Stress', 'High Stress'])\n",
    "    plt.tight_layout()\n",
    "    plt.show()\n",
    "    \n",
    "    # 3. SHAP Analysis\n",
    "    shap.initjs()\n",
    "    explainer = shap.TreeExplainer(rf_model)\n",
    "    X_sample = pd.DataFrame(X_test_scaled, columns=X.columns).sample(100, random_state=42) if len(X_test_scaled) > 100 else pd.DataFrame(X_test_scaled, columns=X.columns)\n",
    "    shap_values = explainer.shap_values(X_sample)\n",
    "    if isinstance(shap_values, list):\n",
    "        shap_values_to_plot = shap_values[1]\n",
    "    else:\n",
    "        shap_values_to_plot = shap_values\n",
    "    \n",
    "    # SHAP Global Feature Importance\n",
    "    plt.figure(figsize=(10, 6))\n",
    "    plt.title('SHAP Global Feature Importance (Random Forest)')\n",
    "    shap.summary_plot(shap_values_to_plot, X_sample, show=False)\n",
    "    plt.tight_layout()\n",
    "    plt.show()\n",
    "    \n",
    "    # SHAP Interaction/Dependency Plot\n",
    "    try:\n",
    "        shap_interaction_values = explainer.shap_interaction_values(X_sample)\n",
    "        if isinstance(shap_interaction_values, list):\n",
    "            shap_interaction_values = shap_interaction_values[1]\n",
    "        plt.figure(figsize=(10, 8))\n",
    "        plt.title('SHAP Feature Interaction & Dependency Analysis')\n",
    "        shap.summary_plot(shap_interaction_values, X_sample, show=False)\n",
    "        # Key fix for cut off x-axis label\n",
    "        plt.gcf().subplots_adjust(bottom=0.25)\n",
    "        plt.show()\n",
    "    except Exception as e:\n",
    "        print(f'Could not generate interaction plot: {e}')\n",
    "else:\n",
    "    print('Random Forest model not found in classifiers dict.')\n"
]

for cell in notebook.get('cells', []):
    if cell.get('cell_type') == 'code':
        source = cell.get('source', [])
        if len(source) > 0 and 'Generating User Requested Charts' in source[0]:
            cell['source'] = new_cell_code
            print("Found and replaced the cell.")

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)
