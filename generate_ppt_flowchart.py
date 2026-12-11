# ==============================================================================
# PRESENTATION (PPT) OPTIMIZED FLOWCHART GENERATOR
# Generates a horizontal snake-layout flowchart for 16:9 slides.
# ==============================================================================

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Canvas Setup for 16:9 Widescreen
fig, ax = plt.subplots(figsize=(16, 9), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_facecolor('#ffffff')

def draw_rect(x, y, w, h, text):
    rect = patches.Rectangle(
        (x - w/2, y - h/2), w, h,
        facecolor='#ffffff', edgecolor='#000000', linewidth=2.0, zorder=3
    )
    ax.add_patch(rect)
    ax.text(x, y, text, color='#000000', fontsize=11, fontweight='bold',
            ha='center', va='center', zorder=4)

def draw_rounded_rect(x, y, w, h, text):
    rect = patches.FancyBboxPatch(
        (x - w/2, y - h/2), w, h,
        boxstyle="round,pad=0.05",
        facecolor='#ffffff', edgecolor='#000000', linewidth=2.0, zorder=3
    )
    ax.add_patch(rect)
    ax.text(x, y, text, color='#000000', fontsize=11, fontweight='bold',
            ha='center', va='center', zorder=4)

def draw_arrow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color="#000000", lw=2.0, mutation_scale=20), zorder=2)

def draw_orthogonal_arrow(coords):
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]
    ax.plot(xs, ys, color='#000000', linewidth=2.0, zorder=2)
    ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]),
                arrowprops=dict(arrowstyle="-|>", color="#000000", lw=2.0, mutation_scale=20), zorder=2)


# Layout constraints
w_val = 2.6
h_val = 1.0

# Define Coordinates
row1_y = 7.0
row2_y = 4.5
row3_y = 2.0

col_xs = [2.0, 5.0, 8.0, 11.0, 14.0]

# ================= ROW 1 (Left to Right) =================
draw_rect(col_xs[0], row1_y, w_val, h_val, "1. Dataset\nIngestion\n(3-Hr Matrix)")
draw_arrow(col_xs[0] + w_val/2, row1_y, col_xs[1] - w_val/2, row1_y)

draw_rect(col_xs[1], row1_y, w_val, h_val, "2. Data\nCleaning &\nMapping")
draw_arrow(col_xs[1] + w_val/2, row1_y, col_xs[2] - w_val/2, row1_y)

draw_rect(col_xs[2], row1_y, w_val, h_val, "3. Feature\nSelection\n(Variance/ANOVA)")
draw_arrow(col_xs[2] + w_val/2, row1_y, col_xs[3] - w_val/2, row1_y)

draw_rect(col_xs[3], row1_y, w_val, h_val, "4. Feature\nEngineering\n(Aggregates)")
draw_arrow(col_xs[3] + w_val/2, row1_y, col_xs[4] - w_val/2, row1_y)

draw_rect(col_xs[4], row1_y, w_val, h_val, "5. Stratified\nTrain/Test\nSplit")

# Vertical drop from Row 1 to Row 2
draw_orthogonal_arrow([(col_xs[4], row1_y - h_val/2), (col_xs[4], row2_y + h_val/2)])

# ================= ROW 2 (Right to Left) =================
draw_rect(col_xs[4], row2_y, w_val, h_val, "6. SMOTE\nResampling\n(Train Only)")
draw_arrow(col_xs[4] - w_val/2, row2_y, col_xs[3] + w_val/2, row2_y)

draw_rect(col_xs[3], row2_y, w_val, h_val, "7. Robust\nOutlier\nScaling")
draw_arrow(col_xs[3] - w_val/2, row2_y, col_xs[2] + w_val/2, row2_y)

draw_rect(col_xs[2], row2_y, w_val, h_val, "8. ML Models\nTraining\n(Ensemble)")
draw_arrow(col_xs[2] - w_val/2, row2_y, col_xs[1] + w_val/2, row2_y)

draw_rect(col_xs[1], row2_y, w_val, h_val, "9. Stress\nLevel\nPrediction")
draw_arrow(col_xs[1] - w_val/2, row2_y, col_xs[0] + w_val/2, row2_y)

draw_rect(col_xs[0], row2_y, w_val, h_val, "10. Performance\nMetrics &\nComparison")

# Vertical drop from Row 2 to Row 3
draw_orthogonal_arrow([(col_xs[0], row2_y - h_val/2), (col_xs[0], row3_y + h_val/2)])

# ================= ROW 3 (Left to Right) =================
draw_rect(col_xs[0], row3_y, w_val, h_val, "11. Best Model\nSelection\n& Export")
draw_arrow(col_xs[0] + w_val/2, row3_y, col_xs[1] - w_val/2, row3_y)

draw_rect(col_xs[1], row3_y, w_val, h_val, "12. XAI (SHAP)\nGlobal\nInterpretability")
draw_arrow(col_xs[1] + w_val/2, row3_y, col_xs[2] - w_val/2, row3_y)

draw_rect(col_xs[2], row3_y, w_val, h_val, "13. XAI (LIME)\nLocal\nInterpretability")
draw_arrow(col_xs[2] + w_val/2, row3_y, col_xs[3] - w_val/2, row3_y)

draw_rounded_rect(col_xs[3], row3_y, w_val, h_val, "14. Final System\nReady for\nDeployment")

# Axes limits and hide system axis lines
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis('off')

# Save layout
plt.tight_layout()
plt.savefig('pipeline_ppt_flowchart.png', facecolor='#ffffff', edgecolor='none', bbox_inches='tight')
print("[SUCCESS] PPT style flowchart successfully generated as pipeline_ppt_flowchart.png")
