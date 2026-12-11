import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Create figure
fig, ax = plt.subplots(figsize=(10, 14))
ax.set_xlim(0, 10)
ax.set_ylim(0, 15)
ax.axis('off')

# Helper function to draw boxes
def draw_box(ax, x, y, width, height, text, bg_color='white', edge_color='black', text_size=10, box_style='round,pad=0.3', font_weight='normal'):
    box = mpatches.FancyBboxPatch((x - width/2, y - height/2), width, height,
                                  boxstyle=box_style,
                                  edgecolor=edge_color, facecolor=bg_color, lw=1.5)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center', fontsize=text_size, weight=font_weight, fontname='Times New Roman')

# Helper function to draw arrows
def draw_arrow(ax, x1, y1, x2, y2):
    ax.annotate("",
                xy=(x2, y2), xycoords='data',
                xytext=(x1, y1), textcoords='data',
                arrowprops=dict(arrowstyle="->", color="black", lw=1.5))

# Colors matching the user's sample
light_blue = '#ADD8E6'
light_yellow = '#FFFFE0'
white = '#FFFFFF'

# Nodes definitions: (x, y, width, height, text, bg_color, font_weight, boxstyle)
nodes = {
    "Start": (5, 14, 1.5, 0.6, "Start", light_blue, 'bold', 'round,pad=0.5'),
    
    "DataCollection": (5, 12.5, 3, 0.6, "Data Collection", light_yellow, 'bold', 'square,pad=0.3'),
    "Dataset": (5, 11, 4.5, 0.8, "StudentLife Dataset\n(Smartphone Passive Sensing)", white, 'normal', 'square,pad=0.3'),
    
    "Preprocessing": (5, 9.5, 3, 0.6, "Data Preprocessing", light_yellow, 'bold', 'square,pad=0.3'),
    "PrepDetails": (5, 8, 4.5, 0.8, "Median Imputation & Variance Threshold\nSMOTE Resampling & Robust Scaling", white, 'normal', 'square,pad=0.3'),
    
    "FeatureEng": (5, 6.5, 3, 0.6, "Feature Engineering", light_yellow, 'bold', 'square,pad=0.3'),
    "FeatDetails": (5, 5, 4.5, 0.8, "ANOVA Top 500 Features &\nActive Interaction Metrics", white, 'normal', 'square,pad=0.3'),
    
    "ModelTraining": (5, 3.5, 3, 0.6, "Model Training", light_yellow, 'bold', 'square,pad=0.3'),
    "BaseModels": (5, 2.3, 2, 0.5, "Base Models", white, 'normal', 'square,pad=0.3'),
    
    # 5 Base models side by side
    "SVM": (1.4, 1.3, 1.5, 0.5, "SVM", white, 'normal', 'square,pad=0.3'),
    "LightGBM": (3.2, 1.3, 1.5, 0.5, "LightGBM", white, 'normal', 'square,pad=0.3'),
    "XGBoost": (5.0, 1.3, 1.5, 0.5, "XGBoost", white, 'normal', 'square,pad=0.3'),
    "ExtraTrees": (6.8, 1.3, 1.5, 0.5, "Extra Trees", white, 'normal', 'square,pad=0.3'),
    "CatBoost": (8.6, 1.3, 1.5, 0.5, "CatBoost", white, 'normal', 'square,pad=0.3'),
    
    "Stacking": (5, 0.1, 3.5, 0.6, "Stacking Ensemble", light_yellow, 'bold', 'square,pad=0.3'),
    "MetaLearner": (5, -1.1, 4, 0.6, "Meta-Learner (Logistic Regression)", white, 'bold', 'square,pad=0.3'),
    
    "XAI": (5, -2.5, 3.5, 0.6, "Explainability & Evaluation", light_yellow, 'bold', 'square,pad=0.3'),
    "XAIDetails": (5, -3.7, 4.5, 0.8, "SHAP (Global) & LIME (Local)\nAccuracy > 90%", white, 'normal', 'square,pad=0.3'),
}

# Shift everything up since we added negative y coordinates
shift_y = 4.5
for k, v in nodes.items():
    nodes[k] = (v[0], v[1] + shift_y, v[2], v[3], v[4], v[5], v[6], v[7])

# Draw nodes
for key, (x, y, w, h, text, bg, fw, bs) in nodes.items():
    draw_box(ax, x, y, w, h, text, bg_color=bg, font_weight=fw, box_style=bs, text_size=11)

# Draw arrows
# Vertical main flow
draw_arrow(ax, 5, nodes["Start"][1] - nodes["Start"][3]/2, 5, nodes["DataCollection"][1] + nodes["DataCollection"][3]/2)
draw_arrow(ax, 5, nodes["DataCollection"][1] - nodes["DataCollection"][3]/2, 5, nodes["Dataset"][1] + nodes["Dataset"][3]/2)
draw_arrow(ax, 5, nodes["Dataset"][1] - nodes["Dataset"][3]/2, 5, nodes["Preprocessing"][1] + nodes["Preprocessing"][3]/2)
draw_arrow(ax, 5, nodes["Preprocessing"][1] - nodes["Preprocessing"][3]/2, 5, nodes["PrepDetails"][1] + nodes["PrepDetails"][3]/2)
draw_arrow(ax, 5, nodes["PrepDetails"][1] - nodes["PrepDetails"][3]/2, 5, nodes["FeatureEng"][1] + nodes["FeatureEng"][3]/2)
draw_arrow(ax, 5, nodes["FeatureEng"][1] - nodes["FeatureEng"][3]/2, 5, nodes["FeatDetails"][1] + nodes["FeatDetails"][3]/2)
draw_arrow(ax, 5, nodes["FeatDetails"][1] - nodes["FeatDetails"][3]/2, 5, nodes["ModelTraining"][1] + nodes["ModelTraining"][3]/2)
draw_arrow(ax, 5, nodes["ModelTraining"][1] - nodes["ModelTraining"][3]/2, 5, nodes["BaseModels"][1] + nodes["BaseModels"][3]/2)

# Base models branching
base_bottom_y = nodes["BaseModels"][1] - nodes["BaseModels"][3]/2
draw_arrow(ax, 5, base_bottom_y, nodes["SVM"][0], nodes["SVM"][1] + nodes["SVM"][3]/2)
draw_arrow(ax, 5, base_bottom_y, nodes["LightGBM"][0], nodes["LightGBM"][1] + nodes["LightGBM"][3]/2)
draw_arrow(ax, 5, base_bottom_y, nodes["XGBoost"][0], nodes["XGBoost"][1] + nodes["XGBoost"][3]/2)
draw_arrow(ax, 5, base_bottom_y, nodes["ExtraTrees"][0], nodes["ExtraTrees"][1] + nodes["ExtraTrees"][3]/2)
draw_arrow(ax, 5, base_bottom_y, nodes["CatBoost"][0], nodes["CatBoost"][1] + nodes["CatBoost"][3]/2)

# Joining to Stacking
stack_top_y = nodes["Stacking"][1] + nodes["Stacking"][3]/2
draw_arrow(ax, nodes["SVM"][0], nodes["SVM"][1] - nodes["SVM"][3]/2, 5, stack_top_y)
draw_arrow(ax, nodes["LightGBM"][0], nodes["LightGBM"][1] - nodes["LightGBM"][3]/2, 5, stack_top_y)
draw_arrow(ax, nodes["XGBoost"][0], nodes["XGBoost"][1] - nodes["XGBoost"][3]/2, 5, stack_top_y)
draw_arrow(ax, nodes["ExtraTrees"][0], nodes["ExtraTrees"][1] - nodes["ExtraTrees"][3]/2, 5, stack_top_y)
draw_arrow(ax, nodes["CatBoost"][0], nodes["CatBoost"][1] - nodes["CatBoost"][3]/2, 5, stack_top_y)

# Meta Learner and XAI
draw_arrow(ax, 5, nodes["Stacking"][1] - nodes["Stacking"][3]/2, 5, nodes["MetaLearner"][1] + nodes["MetaLearner"][3]/2)
draw_arrow(ax, 5, nodes["MetaLearner"][1] - nodes["MetaLearner"][3]/2, 5, nodes["XAI"][1] + nodes["XAI"][3]/2)
draw_arrow(ax, 5, nodes["XAI"][1] - nodes["XAI"][3]/2, 5, nodes["XAIDetails"][1] + nodes["XAIDetails"][3]/2)

# Title at the bottom
plt.text(5, 0, "Figure 4.1. Architecture Design", ha='center', va='center', fontsize=12, fontweight='bold', fontname='Times New Roman')

plt.tight_layout()
plt.savefig('architecture_design_flowchart.png', dpi=300, bbox_inches='tight')
print("Flowchart saved as 'architecture_design_flowchart.png'")
