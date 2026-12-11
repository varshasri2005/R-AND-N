# ==============================================================================
# TEXTBOOK STYLE PIPELINE FLOWCHART GENERATOR
# Generates a pure academic/textbook style black-and-white flowchart.
# ==============================================================================

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Canvas Setup
fig, ax = plt.subplots(figsize=(10, 18), dpi=300)
fig.patch.set_facecolor('#ffffff')  # Clean white background
ax.set_facecolor('#ffffff')

# Custom functions for drawing textbook shapes
def draw_rect(x, y, w, h, text):
    # Standard operation block
    rect = patches.Rectangle(
        (x - w/2, y - h/2), w, h,
        facecolor='#ffffff', edgecolor='#000000', linewidth=1.5, zorder=3
    )
    ax.add_patch(rect)
    ax.text(x, y, text, color='#000000', fontsize=9, fontweight='bold',
            ha='center', va='center', zorder=4)

def draw_rounded_rect(x, y, w, h, text):
    # Rounded terminal block
    rect = patches.FancyBboxPatch(
        (x - w/2, y - h/2), w, h,
        boxstyle="round,pad=0.05",
        facecolor='#ffffff', edgecolor='#000000', linewidth=1.5, zorder=3
    )
    ax.add_patch(rect)
    ax.text(x, y, text, color='#000000', fontsize=9, fontweight='bold',
            ha='center', va='center', zorder=4)

def draw_orthogonal_arrow(coords, text="", text_offset=(0, 0)):
    # coords is a list of tuples: [(x1, y1), (x2, y2), ...]
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]
    
    # Plot connecting lines
    ax.plot(xs, ys, color='#000000', linewidth=1.5, zorder=2)
    
    # Draw arrow head at the last segment end point
    dx = xs[-1] - xs[-2]
    dy = ys[-1] - ys[-2]
    
    if dx > 0:    # Heading Right
        ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]),
                    arrowprops=dict(arrowstyle="-|>", color="#000000", lw=1.5, mutation_scale=15), zorder=2)
    elif dx < 0:  # Heading Left
        ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]),
                    arrowprops=dict(arrowstyle="-|>", color="#000000", lw=1.5, mutation_scale=15), zorder=2)
    elif dy > 0:  # Heading Up
        ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]),
                    arrowprops=dict(arrowstyle="-|>", color="#000000", lw=1.5, mutation_scale=15), zorder=2)
    else:         # Heading Down
        ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]),
                    arrowprops=dict(arrowstyle="-|>", color="#000000", lw=1.5, mutation_scale=15), zorder=2)
        
    # Draw label if present
    if text:
        mid_x = (xs[0] + xs[1]) / 2 + text_offset[0]
        mid_y = (ys[0] + ys[1]) / 2 + text_offset[1]
        ax.text(mid_x, mid_y, text, color='#000000', fontsize=9, va='center', ha='center', zorder=5)

# Coordinate Layout definitions
w_val = 4.2
h_val = 0.7
spacing = 1.1

current_y = 15.0

def step(text, y):
    draw_rect(5.0, y, w_val, h_val, text)
    if y != 15.0:
        draw_orthogonal_arrow([(5.0, y + spacing - h_val/2), (5.0, y + h_val/2)])

# 1. Dataset Ingestion
step("1. Dataset Ingestion\n(StudentLife 3-Hour Matrix)", current_y)
current_y -= spacing

# 2. Data Cleaning & Target Mapping
step("2. Data Cleaning\n& Target Mapping", current_y)
current_y -= spacing

# 3. Feature Selection
step("3. Feature Selection\n(Variance & SelectKBest)", current_y)
current_y -= spacing

# 4. Feature Engineering
step("4. Feature Engineering\n(App aggregates/Stability)", current_y)
current_y -= spacing

# 5. Stratified Train/Test Split
step("5. Stratified\nTrain/Test Split (80/20)", current_y)
current_y -= spacing

# 6. SMOTE Resampling
step("6. SMOTE Resampling\n(Train Partition Only)", current_y)
current_y -= spacing

# 7. Robust Scaling
step("7. Robust Outlier Scaling\n(RobustScaler)", current_y)
current_y -= spacing

# 8. Model Training
step("8. ML Models Training\n(KNN, RF, XGB, Stacking, etc.)", current_y)
current_y -= spacing

# 9. Stress Level Prediction
step("9. Stress Level Prediction\n(On Unseen Test Data)", current_y)
current_y -= spacing

# 10. Performance Check
step("10. Model Comparison &\nPerformance Metrics", current_y)
current_y -= spacing

# 11. Best Model Selection & Export
step("11. Best Model Selection & Export\n(Random Forest & Pipeline Serialization)", current_y)
current_y -= spacing

# 12. SHAP Global XAI
step("12. Explainable AI (SHAP)\nGlobal Interpretability", current_y)
current_y -= spacing

# 13. LIME Local XAI
step("13. Explainable AI (LIME)\nLocal Interpretability", current_y)
current_y -= spacing

# 14. Terminal Ready
draw_rounded_rect(5.0, current_y, w_val, h_val, "Final Stress Prediction\nSystem Ready")
draw_orthogonal_arrow([(5.0, current_y + spacing - h_val/2), (5.0, current_y + h_val/2)])


# Title and subtitle banner removed as requested.

# Axes limits and hide system axis lines
ax.set_xlim(0.5, 9.5)
ax.set_ylim(current_y - 1.0, 16.5)
ax.axis('off')

# Save layout
plt.tight_layout()
plt.savefig('pipeline_textbook_flowchart.png', facecolor='#ffffff', edgecolor='none', bbox_inches='tight')
print("[SUCCESS] Textbook style flowchart successfully generated as pipeline_textbook_flowchart.png")
