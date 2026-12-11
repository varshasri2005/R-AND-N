import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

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

def generate_architecture(model_name, subtitle, filename, steps_text):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.axis('off')

    light_blue = '#ADD8E6'
    light_yellow = '#FFFFE0'
    light_green = '#90EE90'
    white = '#FFFFFF'

    nodes = {
        "Input": (5, 12, 4, 1, "Input Data\n(Preprocessed Sensor & App Data)", light_blue, 'bold', 'round'),
        "Model": (5, 9, 5, 1.5, f"{model_name}\n{subtitle}", light_green, 'bold', 'square'),
        "Details": (5, 6, 6, 2, steps_text, light_yellow, 'normal', 'square'),
        "Output": (5, 3, 3, 1, "Stress Level Prediction\n(Low / Moderate / High)", white, 'bold', 'ellipse')
    }

    for k, v in nodes.items():
        draw_box(ax, *v)

    draw_arrow(ax, 5, 11.5, 5, 9.75)
    draw_arrow(ax, 5, 8.25, 5, 7)
    draw_arrow(ax, 5, 5, 5, 3.5)

    plt.text(5, 1, f"{model_name} Architecture Diagram", ha='center', va='center', fontsize=14, fontweight='bold', fontfamily='serif')

    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()

# 1. LightGBM
generate_architecture(
    "LightGBM", 
    "(Light Gradient Boosting Machine)", 
    "architecture_LightGBM.png", 
    "Gradient-based One-Side Sampling (GOSS)\nExclusive Feature Bundling (EFB)\nLeaf-wise tree growth\nOptimized for speed and efficiency"
)

# 2. CatBoost
generate_architecture(
    "CatBoost", 
    "(Categorical Boosting)", 
    "architecture_CatBoost.png", 
    "Ordered Boosting (prevents target leakage)\nSymmetric Trees (prevents overfitting)\nNative handling of categorical data\nRobust to default hyperparameters"
)

# 3. XGBoost
generate_architecture(
    "XGBoost", 
    "(Extreme Gradient Boosting)", 
    "architecture_XGBoost.png", 
    "Level-wise tree growth\nRegularization (L1 & L2) to prevent overfitting\nSparsity-aware split finding\nHardware optimization (cache awareness)"
)

# 4. Extra Trees
generate_architecture(
    "Extra Trees", 
    "(Extremely Randomized Trees)", 
    "architecture_ExtraTrees.png", 
    "Random subset of features for splits\nRandomly selects cut-points\nCreates multiple uncorrelated trees\nReduces variance and prevents overfitting"
)

# 5. Stacking Ensemble
fig, ax = plt.subplots(figsize=(10, 12))
ax.set_xlim(0, 10)
ax.set_ylim(0, 14)
ax.axis('off')

draw_box(ax, 5, 13, 5, 1, "Input Data\n(Preprocessed Sensor & App Data)", '#ADD8E6', 'bold', 'round')

draw_box(ax, 2, 10, 2, 1, "LightGBM", '#FFFFE0', 'bold', 'square')
draw_box(ax, 4, 10, 2, 1, "CatBoost", '#FFFFE0', 'bold', 'square')
draw_box(ax, 6, 10, 2, 1, "XGBoost", '#FFFFE0', 'bold', 'square')
draw_box(ax, 8, 10, 2, 1, "Extra Trees", '#FFFFE0', 'bold', 'square')

draw_box(ax, 5, 7, 6, 1.5, "Meta-Learner\n(Logistic Regression / MLP)", '#90EE90', 'bold', 'square')

draw_box(ax, 5, 4, 4, 1, "Final Stress Level Prediction", '#FFFFFF', 'bold', 'ellipse')

draw_arrow(ax, 5, 12.5, 2, 10.5)
draw_arrow(ax, 5, 12.5, 4, 10.5)
draw_arrow(ax, 5, 12.5, 6, 10.5)
draw_arrow(ax, 5, 12.5, 8, 10.5)

draw_arrow(ax, 2, 9.5, 5, 7.75)
draw_arrow(ax, 4, 9.5, 5, 7.75)
draw_arrow(ax, 6, 9.5, 5, 7.75)
draw_arrow(ax, 8, 9.5, 5, 7.75)

draw_arrow(ax, 5, 6.25, 5, 4.5)

plt.text(5, 2, "Stacking Ensemble Architecture Diagram", ha='center', va='center', fontsize=14, fontweight='bold', fontfamily='serif')

plt.tight_layout()
plt.savefig("architecture_Stacking.png", dpi=300, bbox_inches='tight')
plt.close()
