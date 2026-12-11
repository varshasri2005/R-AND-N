# ==============================================================================
# PIPELINE ARCHITECTURE FLOWCHART GENERATOR
# Generates a premium vector-style flowchart for the 13-step ML pipeline.
# ==============================================================================

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Setup custom styling
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Liberation Sans']

# Canvas size and settings
fig, ax = plt.subplots(figsize=(15, 11), dpi=300)
fig.patch.set_facecolor('#111827')  # Deep dark slate background
ax.set_facecolor('#111827')

# Coordinates for the 13 steps in a 4-column S-shaped flow layout
# Row 3 (y=5.0): Col 0 -> Col 3 (1 -> 2 -> 3 -> 4)
# Row 2 (y=3.5): Col 3 -> Col 0 (5 <- 6 <- 7 <- 8)
# Row 1 (y=2.0): Col 0 -> Col 3 (9 -> 10 -> 11 -> 12)
# Row 0 (y=0.5): Col 3 (13 centered under 12)

steps = {
    1:  {"name": "1. StudentLife\nDataset Ingestion", "x": 1.5, "y": 7.5, "type": "data"},
    2:  {"name": "2. Data Cleaning\n& Target Mapping", "x": 4.5, "y": 7.5, "type": "data"},
    3:  {"name": "3. Feature Selection\n(Variance/SelectKBest)", "x": 7.5, "y": 7.5, "type": "data"},
    4:  {"name": "4. Feature Engineering\n(App/Signal Stability)", "x": 10.5, "y": 7.5, "type": "data"},
    
    5:  {"name": "5. Stratified\nTrain/Test Split", "x": 10.5, "y": 5.2, "type": "prep"},
    6:  {"name": "6. SMOTE\nResampling", "x": 7.5, "y": 5.2, "type": "prep"},
    7:  {"name": "7. Robust Outlier\nScaling (RobustScaler)", "x": 4.5, "y": 5.2, "type": "prep"},
    8:  {"name": "8. ML Models Training\n(Ensembles & Stacking)", "x": 1.5, "y": 5.2, "type": "model"},
    
    9:  {"name": "9. Stress Level\nPrediction", "x": 1.5, "y": 2.9, "type": "model"},
    10: {"name": "10. Model Comparison\n& Metrics Evaluation", "x": 4.5, "y": 2.9, "type": "model"},
    11: {"name": "11. Best Model\nSelection & Export", "x": 7.5, "y": 2.9, "type": "model"},
    12: {"name": "12. SHAP Global XAI\n(Feature Importance)", "x": 10.5, "y": 2.9, "type": "xai"},
    
    13: {"name": "13. LIME Local XAI\n(Instance Explanation)", "x": 10.5, "y": 0.6, "type": "xai"}
}

# Color palettes for different pipeline stages
colors = {
    "data":  {"face": "#1e1b4b", "border": "#4f46e5"},  # Indigo theme
    "prep":  {"face": "#062f2c", "border": "#0d9488"},  # Teal theme
    "model": {"face": "#064e3b", "border": "#059669"},  # Emerald theme
    "xai":   {"face": "#2e1065", "border": "#7c3aed"}   # Purple theme
}

box_width = 2.4
box_height = 1.1

# Draw connections
def draw_arrow(start_x, start_y, end_x, end_y, connection_type="direct"):
    ax.annotate(
        "", 
        xy=(end_x, end_y), 
        xytext=(start_x, start_y),
        arrowprops=dict(
            arrowstyle="-|>", 
            color="#94a3b8", 
            lw=2.5, 
            mutation_scale=20,
            shrinkA=0,
            shrinkB=0
        )
    )

# Connect boxes in order
# Row 3 (Left-to-Right)
draw_arrow(2.7, 7.5, 3.3, 7.5)   # 1 -> 2
draw_arrow(5.7, 7.5, 6.3, 7.5)   # 2 -> 3
draw_arrow(8.7, 7.5, 9.3, 7.5)   # 3 -> 4

# Link Row 3 to Row 2
draw_arrow(10.5, 6.95, 10.5, 5.75) # 4 -> 5

# Row 2 (Right-to-Left)
draw_arrow(9.3, 5.2, 8.7, 5.2)   # 5 -> 6
draw_arrow(6.3, 5.2, 5.7, 5.2)   # 6 -> 7
draw_arrow(3.3, 5.2, 2.7, 5.2)   # 7 -> 8

# Link Row 2 to Row 1
draw_arrow(1.5, 4.65, 1.5, 3.45)   # 8 -> 9

# Row 1 (Left-to-Right)
draw_arrow(2.7, 2.9, 3.3, 2.9)   # 9 -> 10
draw_arrow(5.7, 2.9, 6.3, 2.9)   # 10 -> 11
draw_arrow(8.7, 2.9, 9.3, 2.9)   # 11 -> 12

# Link Row 1 to Row 0
draw_arrow(10.5, 2.35, 10.5, 1.15) # 12 -> 13


# Draw step boxes
for step_id, info in steps.items():
    palette = colors[info["type"]]
    
    # Rounded rectangular box
    rect = patches.FancyBboxPatch(
        (info["x"] - box_width/2, info["y"] - box_height/2),
        box_width, 
        box_height,
        boxstyle="round,pad=0.1",
        facecolor=palette["face"],
        edgecolor=palette["border"],
        linewidth=2.5,
        zorder=3
    )
    ax.add_patch(rect)
    
    # Text label inside the box
    ax.text(
        info["x"], 
        info["y"], 
        info["name"], 
        color="#f8fafc", 
        fontsize=10, 
        fontweight='bold',
        ha='center', 
        va='center',
        zorder=4
    )

# Title and subtitle banner
ax.text(6.0, 9.4, "PROPOSED SMARTPHONE-BASED STRESS PREDICTION ML PIPELINE", 
        color="#f1f5f9", fontsize=18, fontweight='bold', ha='center', va='center')
ax.text(6.0, 9.0, "13-Step Automated Process Workflow with Multi-Model Ensemble & Explainable AI (XAI)", 
        color="#94a3b8", fontsize=12, style='italic', ha='center', va='center')

# Legend definition
legend_labels = [
    ("Data Ingestion & Cleaning", "data"),
    ("Data Prep & Resampling", "prep"),
    ("Modeling & Optimization", "model"),
    ("Model Explainability (XAI)", "xai")
]

legend_x = 1.0
legend_y = -0.3
for label, ltype in legend_labels:
    palette = colors[ltype]
    rect = patches.FancyBboxPatch(
        (legend_x, legend_y),
        0.5, 0.25,
        boxstyle="round,pad=0.03",
        facecolor=palette["face"],
        edgecolor=palette["border"],
        linewidth=2.0
    )
    ax.add_patch(rect)
    ax.text(legend_x + 0.65, legend_y + 0.12, label, color="#cbd5e1", fontsize=10, fontweight='bold', va='center')
    legend_x += 2.8

# Axes limits and hide system axis lines
ax.set_xlim(-0.5, 12.5)
ax.set_ylim(-0.7, 10.0)
ax.axis('off')

# Save layout
plt.tight_layout()
plt.savefig('pipeline_architecture.png', facecolor='#111827', edgecolor='none', bbox_inches='tight')
print("[SUCCESS] Pipeline architecture flowchart successfully generated as pipeline_architecture.png")
