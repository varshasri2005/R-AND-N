import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(12, 12))
ax.set_xlim(0, 12)
ax.set_ylim(0, 16)
ax.axis('off')

def draw_box(ax, x, y, width, height, text, bg_color, font_weight, style):
    edge_color = 'black'
    if style == 'round':
        box = mpatches.FancyBboxPatch((x - width/2, y - height/2), width, height, boxstyle='round,pad=0.3', edgecolor=edge_color, facecolor=bg_color, lw=1.5)
    elif style == 'ellipse':
        box = mpatches.Ellipse((x, y), width, height, edgecolor=edge_color, facecolor=bg_color, lw=1.5)
    else:
        box = mpatches.Rectangle((x - width/2, y - height/2), width, height, edgecolor=edge_color, facecolor=bg_color, lw=1.5)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center', fontsize=11, weight=font_weight, fontfamily='serif')

def draw_arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="black", lw=1.5))

light_blue = '#ADD8E6'
light_yellow = '#FFFFE0'
white = '#FFFFFF'

# Define nodes (x, y, width, height, text, color, weight, style)
nodes = {
    "Start": (6, 15, 1.5, 0.6, "Start", light_blue, 'bold', 'ellipse'),
    "DataCollection": (6, 13.5, 2.5, 0.6, "Data Collection", light_yellow, 'bold', 'square'),
    
    "SensorData": (3.5, 12, 3, 0.8, "Passive Sensor Data\n(StudentLife Dataset)", white, 'normal', 'square'),
    "SurveyData": (6.5, 12, 2.5, 0.8, "Survey Responses\n(EMA Labels)", white, 'normal', 'square'),
    "DataCleaning": (9.5, 12, 2.5, 0.6, "Data Cleaning", light_yellow, 'bold', 'square'),
    
    "TargetMapping": (6.5, 10.5, 3, 0.6, "Target Mapping (3-Class)", white, 'bold', 'square'),
    
    "FeatureEng": (6.5, 9, 3, 0.6, "Feature Engineering", light_yellow, 'bold', 'square'),
    
    "BehavioralMetrics": (4, 7.5, 3, 0.8, "Behavioral Metrics\n(App Usage, Phone Locks)", white, 'normal', 'square'),
    "ContextualMetrics": (9, 7.5, 3, 0.8, "Contextual Metrics\n(Wi-Fi, Bluetooth)", white, 'normal', 'square'),
    
    "ModelTraining": (6.5, 6, 2.5, 0.6, "Model Training", light_yellow, 'bold', 'square'),
    "OptimizedML": (6.5, 4.5, 4.5, 0.8, "Optimized Machine Learning Model\n(e.g., LightGBM / XGBoost)", white, 'bold', 'square'),
    
    "Explainability": (6.5, 2.5, 3.5, 0.6, "Explainability & Evaluation", light_yellow, 'bold', 'square'),
    "EvaluationDetails": (6.5, 1, 4, 0.8, "SHAP (Global) & LIME (Local)\nAccuracy Evaluation", white, 'normal', 'square')
}

for k, v in nodes.items():
    draw_box(ax, *v)

# Arrows
draw_arrow(ax, 6, 14.7, 6, 13.8) # Start to Data Collection

# Data collection branching
draw_arrow(ax, 6, 13.2, 3.5, 12.4)
draw_arrow(ax, 6, 13.2, 6.5, 12.4)
draw_arrow(ax, 7.75, 12, 8.25, 12) # Survey -> Cleaning

# Cleaning -> Mapping
draw_arrow(ax, 6.5, 11.6, 6.5, 10.8)

# Sensor Data pointing down to Behavioral
draw_arrow(ax, 3.5, 11.6, 3.5, 7.9) # Long arrow down

# Mapping -> Feature Eng
draw_arrow(ax, 6.5, 10.2, 6.5, 9.3)

# Feature Eng -> Branches
draw_arrow(ax, 6.5, 8.7, 4, 7.9)
draw_arrow(ax, 6.5, 8.7, 9, 7.9)

# Branches -> Model Training
draw_arrow(ax, 4, 7.1, 6.5, 6.3)
draw_arrow(ax, 9, 7.1, 6.5, 6.3)

# Model Training -> Optimized ML Model
draw_arrow(ax, 6.5, 5.7, 6.5, 4.9)

# Optimized ML Model -> Explainability
draw_arrow(ax, 6.5, 4.1, 6.5, 2.8)

# Explainability -> Evaluation Details
draw_arrow(ax, 6.5, 2.2, 6.5, 1.4)

plt.text(6, -0.2, "Figure 4.1. Architecture Design (Single ML Model)", ha='center', va='center', fontsize=12, fontweight='bold', fontfamily='serif')

plt.tight_layout()
plt.savefig('architecture_design_flowchart_single_ml.png', dpi=300, bbox_inches='tight')
