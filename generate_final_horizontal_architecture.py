import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(16, 8))
ax.set_xlim(0, 24)
ax.set_ylim(0, 10)
ax.axis('off')

def draw_panel(x, width, title):
    # Main panel background
    panel = mpatches.Rectangle((x, 1), width, 7, edgecolor='black', facecolor='#F0F4F8', lw=1.5)
    ax.add_patch(panel)
    # Title separator line
    ax.plot([x, x+width], [7.2, 7.2], color='black', lw=1.5)
    # Title text
    ax.text(x + width/2, 7.6, title, ha='center', va='center', fontsize=12, fontweight='bold', fontfamily='sans-serif')
    return x + width

def draw_inner_box(x, y, w, h, text, bg='#E1E8ED'):
    box = mpatches.FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle='round,pad=0.2', edgecolor='black', facecolor=bg, lw=1)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center', fontsize=10, fontfamily='sans-serif', fontweight='bold')

def draw_arrow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="black", lw=1.5))

# 1. Data Collection
p1_x = 0.5
p1_w = 2.5
draw_panel(p1_x, p1_w, "Data\nCollection")
draw_inner_box(p1_x + p1_w/2, 6, 1.8, 0.6, "GPS")
draw_inner_box(p1_x + p1_w/2, 4.5, 1.8, 0.6, "Screen")
draw_inner_box(p1_x + p1_w/2, 3, 1.8, 0.6, "Typing\nDynamics")
draw_inner_box(p1_x + p1_w/2, 1.5, 1.8, 0.6, "Sleep")
draw_arrow(p1_x + p1_w, 4.5, p1_x + p1_w + 0.5, 4.5)

# 2. Data Preprocessing
p2_x = 3.5
p2_w = 2.5
draw_panel(p2_x, p2_w, "Data\nPreprocessing")
draw_inner_box(p2_x + p2_w/2, 5, 1.8, 0.8, "SMOTE")
draw_inner_box(p2_x + p2_w/2, 2.5, 1.8, 0.8, "RobustScaler")
draw_arrow(p2_x + p2_w, 4.5, p2_x + p2_w + 0.5, 4.5)

# 3. Feature Selection
p3_x = 6.5
p3_w = 2.5
draw_panel(p3_x, p3_w, "Feature\nSelection")
draw_inner_box(p3_x + p3_w/2, 5, 1.8, 0.8, "SelectKBest")
draw_inner_box(p3_x + p3_w/2, 2.5, 1.8, 0.8, "RFE")
draw_arrow(p3_x + p3_w, 4.5, p3_x + p3_w + 0.5, 4.5)

# 4. Stacking Ensemble Model
p4_x = 9.5
p4_w = 5
draw_panel(p4_x, p4_w, "Stacking Ensemble\nModel")
draw_inner_box(p4_x + 1.5, 6, 1.8, 0.8, "XGBoost", bg='#D6EAF8')
draw_inner_box(p4_x + 1.5, 4, 1.8, 0.8, "LightGBM", bg='#EAEDED')
draw_inner_box(p4_x + 1.5, 2, 1.8, 0.8, "CatBoost", bg='#FCF3CF')
draw_inner_box(p4_x + 3.8, 4, 1.5, 1.2, "Meta-\nlearner")

draw_arrow(p4_x + 2.5, 6, p4_x + 3.3, 4.5)
draw_arrow(p4_x + 2.5, 4, p4_x + 3.0, 4)
draw_arrow(p4_x + 2.5, 2, p4_x + 3.3, 3.5)
draw_arrow(p4_x + p4_w, 4.5, p4_x + p4_w + 0.5, 4.5)

# 5. Explainable AI
p5_x = 15
p5_w = 2.5
draw_panel(p5_x, p5_w, "Explainable\nAI")
draw_inner_box(p5_x + p5_w/2, 5.5, 1.8, 0.8, "SHAP")
draw_inner_box(p5_x + p5_w/2, 2.5, 1.8, 0.8, "LIME")
draw_arrow(p5_x + p5_w, 4.5, p5_x + p5_w + 0.5, 4.5)

# 6. Stress Prediction
p6_x = 18
p6_w = 2.5
draw_panel(p6_x, p6_w, "Stress\nPrediction")
draw_inner_box(p6_x + p6_w/2, 6, 1.5, 0.6, "High")
draw_inner_box(p6_x + p6_w/2, 4.5, 1.5, 0.6, "Medium")
draw_inner_box(p6_x + p6_w/2, 3, 1.5, 0.6, "Low")

draw_arrow(p6_x - 0.5, 4.5, p6_x + 0.5, 6)
draw_arrow(p6_x - 0.5, 4.5, p6_x + 0.5, 4.5)
draw_arrow(p6_x - 0.5, 4.5, p6_x + 0.5, 3)

plt.title("Architecture", fontsize=20, fontweight='bold', color='blue', pad=20)
plt.text(12, -0.5, "Figure 4.1: Proposed Stress Prediction Architecture", ha='center', va='center', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('c:/Users/DELL/OneDrive/Desktop/R and D/final_horizontal_architecture.png', dpi=300, bbox_inches='tight')
