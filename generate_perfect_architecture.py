import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(6, 8))
ax.set_xlim(0, 10)
ax.set_ylim(-1.5, 16)
ax.axis('off')

def draw_box(ax, x, y, width, height, text, bg_color, font_weight, style):
    edge_color = 'black'
    if style == 'round':
        box = mpatches.FancyBboxPatch((x - width/2, y - height/2), width, height, boxstyle='round,pad=0.2', edgecolor=edge_color, facecolor=bg_color, lw=1.5)
    elif style == 'ellipse':
        box = mpatches.Ellipse((x, y), width, height, edgecolor=edge_color, facecolor=bg_color, lw=1.5)
    else:
        box = mpatches.Rectangle((x - width/2, y - height/2), width, height, edgecolor=edge_color, facecolor=bg_color, lw=1.5)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center', fontsize=9, weight=font_weight, fontfamily='serif')

def draw_arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="black", lw=1.5, mutation_scale=15))

light_blue = '#ADD8E6'
light_yellow = '#FFFFE0'
white = '#FFFFFF'

nodes = {
    "Start": (5, 15, 1.2, 0.6, "Start", light_blue, 'bold', 'ellipse'),
    "DataCollection": (5, 13.5, 2.5, 0.6, "Data Collection", light_yellow, 'bold', 'square'),
    
    "SensorData": (2.4, 12, 4.4, 0.8, "Passive Sensor Data\n(StudentLife Dataset)", white, 'bold', 'square'),
    "SurveyData": (7.6, 12, 4.4, 0.8, "Survey Responses\n(EMA Labels)", white, 'bold', 'square'),
    "DataCleaning": (7.6, 10.5, 2.8, 0.6, "Data Cleaning", light_yellow, 'bold', 'square'),
    
    "TargetMapping": (5, 9, 3.5, 0.6, "Target Mapping (3-Class)", white, 'bold', 'square'),
    
    "FeatureEng": (5, 7.5, 3.5, 0.6, "Feature Engineering", light_yellow, 'bold', 'square'),
    
    "BehavioralMetrics": (2.6, 6, 4.8, 0.8, "Behavioral Metrics\n(App Usage, Phone Locks)", white, 'bold', 'square'),
    "ContextualMetrics": (7.4, 6, 4.8, 0.8, "Contextual Metrics\n(Wi-Fi, Bluetooth)", white, 'bold', 'square'),
    
    "ModelTraining": (5, 4.5, 3.5, 0.6, "Model Training", light_yellow, 'bold', 'square'),
    "BaseModels": (5, 3.3, 3.0, 0.5, "Base Models", white, 'bold', 'square'),
    
    "SVM": (1.0, 2.0, 1.8, 0.6, "SVM", white, 'bold', 'square'),
    "LightGBM": (3.0, 2.0, 1.8, 0.6, "LightGBM", white, 'bold', 'square'),
    "XGBoost": (5.0, 2.0, 1.8, 0.6, "XGBoost", white, 'bold', 'square'),
    "ExtraTrees": (7.0, 2.0, 1.8, 0.6, "Extra Trees", white, 'bold', 'square'),
    "CatBoost": (9.0, 2.0, 1.8, 0.6, "CatBoost", white, 'bold', 'square'),
    
    "Stacking": (5, 0.5, 4.5, 0.6, "Stacking Ensemble", light_yellow, 'bold', 'square'),
    "MetaLearner": (5, -1, 5.0, 0.6, "Meta-Learner (Logistic Regression)", white, 'bold', 'square')
}

for k, v in nodes.items():
    draw_box(ax, *v)

draw_arrow(ax, 5, 14.7, 5, 13.8) 
draw_arrow(ax, 5, 13.2, 2.4, 12.4)
draw_arrow(ax, 5, 13.2, 7.6, 12.4)
draw_arrow(ax, 7.6, 11.6, 7.6, 10.8) 
draw_arrow(ax, 7.6, 10.2, 5, 9.3)
draw_arrow(ax, 2.4, 11.6, 2.6, 6.4) 
draw_arrow(ax, 5, 8.7, 5, 7.8)
draw_arrow(ax, 5, 7.2, 2.6, 6.4)
draw_arrow(ax, 5, 7.2, 7.4, 6.4)
draw_arrow(ax, 2.6, 5.6, 5, 4.8)
draw_arrow(ax, 7.4, 5.6, 5, 4.8)
draw_arrow(ax, 5, 4.2, 5, 3.55)
draw_arrow(ax, 5, 3.05, 1.0, 2.3)
draw_arrow(ax, 5, 3.05, 3.0, 2.3)
draw_arrow(ax, 5, 3.05, 5.0, 2.3)
draw_arrow(ax, 5, 3.05, 7.0, 2.3)
draw_arrow(ax, 5, 3.05, 9.0, 2.3)
draw_arrow(ax, 1.0, 1.7, 5, 0.8)
draw_arrow(ax, 3.0, 1.7, 5, 0.8)
draw_arrow(ax, 5.0, 1.7, 5, 0.8)
draw_arrow(ax, 7.0, 1.7, 5, 0.8)
draw_arrow(ax, 9.0, 1.7, 5, 0.8)
draw_arrow(ax, 5, 0.2, 5, -0.7)

plt.tight_layout()
plt.savefig('PaperStyle_Overall_Architecture.png', dpi=600, bbox_inches='tight')
