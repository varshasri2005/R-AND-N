import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_template(ax, slide_number):
    ax.axis('off')
    # Background
    fig.patch.set_facecolor('#f4f4f6')
    ax.set_facecolor('#f4f4f6')
    
    # White slide background
    rect = patches.Rectangle((0, 0), 16, 9, facecolor='#ffffff', edgecolor='none', zorder=1)
    ax.add_patch(rect)
    
    # Left green bar
    left_bar = patches.Rectangle((0, 0), 1.2, 9, facecolor='#c3d7b4', edgecolor='none', zorder=2)
    ax.add_patch(left_bar)
    
    # Top left curve
    curve = patches.Ellipse((1.2, 9), width=5, height=3, facecolor='#c3d7b4', edgecolor='none', zorder=2)
    ax.add_patch(curve)
    
    # College Text on left
    ax.text(0.6, 4.5, "KONGU ENGINEERING COLLEGE", color='#800080', fontsize=16, 
            fontweight='bold', rotation=90, ha='center', va='center', zorder=3, family='serif')
    
    # Slide number
    ax.text(0.6, 8.5, str(slide_number), color='white', fontsize=12, ha='center', va='center', zorder=3)
    
    # Bottom right date
    ax.text(15.5, 0.5, "28/08/2026", color='black', fontsize=10, ha='right', va='center', zorder=3)

# ==========================================
# SLIDE 1: OBSERVATION
# ==========================================
fig, ax = plt.subplots(figsize=(16, 9), dpi=200)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
draw_template(ax, 24)

# Title
ax.text(2.0, 7.5, "Observation:", color='#000080', fontsize=26, fontweight='bold', ha='left', va='center', zorder=4)

# Bullet points
bullets = [
    "• 86.24% test accuracy achieved using the Random Forest classifier.",
    "• 85.83% F1-score for High vs. Normal/Low stress prediction.",
    "• 85.95% Precision and 86.24% Recall demonstrating excellent class balance.",
    "• Temporal 3-hour windowing successfully captures contextual behavioral trends.",
    "• Feature selection (ANOVA), SMOTE balancing, and XAI interpretability (SHAP/LIME)\n  were successfully applied."
]

y_pos = 6.0
for bullet in bullets:
    ax.text(2.5, y_pos, bullet, color='black', fontsize=14, ha='left', va='top', zorder=4)
    y_pos -= 1.0

plt.tight_layout()
plt.savefig('presentation_observation.png', bbox_inches='tight')
plt.close()

# ==========================================
# SLIDE 2: FINAL SUMMARY
# ==========================================
fig, ax = plt.subplots(figsize=(16, 9), dpi=200)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
draw_template(ax, 25)

# Title
ax.text(8.5, 8.0, "SMARTPHONE-BASED STRESS PREDICTION PROJECT", color='black', fontsize=18, fontweight='bold', ha='center', va='center', zorder=4)
ax.text(8.5, 7.6, "FINAL RESULT SUMMARY", color='black', fontsize=14, fontweight='bold', ha='center', va='center', zorder=4)

# Section 1: DATASET
ax.text(2.0, 6.8, "DATASET", color='black', fontsize=12, fontweight='bold', ha='left', zorder=4)
ax.text(2.0, 6.4, "Dataset\nTraining Samples\nTesting Samples\nInput Features\nTarget", color='black', fontsize=10, ha='left', va='top', zorder=4)
ax.text(4.5, 6.4, ": StudentLife 3-Hour Temporal Matrix\n: ~5,000 balanced samples (SMOTE)\n: 1,250 test samples\n: Top 500 optimized behavioral features\n: Normal/Low Stress / High Stress", color='black', fontsize=10, ha='left', va='top', zorder=4)

# Section 2: MODEL RESULTS
ax.text(2.0, 4.8, "MODEL RESULTS", color='black', fontsize=12, fontweight='bold', ha='left', zorder=4)
ax.text(2.0, 4.4, "Model\nTest Accuracy\nPrecision\nRecall\nF1-Score", color='black', fontsize=10, ha='left', va='top', zorder=4)
ax.text(4.5, 4.4, ": Optimized Random Forest (RF)\n: 86.24%\n: 85.95%\n: 86.24%\n: 85.83%", color='black', fontsize=10, ha='left', va='top', zorder=4)

# Section 3: R&D IMPROVEMENTS
ax.text(2.0, 3.0, "R&D IMPROVEMENTS", color='black', fontsize=12, fontweight='bold', ha='left', zorder=4)
improvements = (
    "• Data balancing for minority stress class using SMOTE\n"
    "• Behavioral and temporal feature engineering (3-Hour consecutive windows)\n"
    "• ANOVA F-test feature selection for top 500 predictors\n"
    "• Multiple ensemble configurations and classifiers evaluated\n"
    "• Global (SHAP) and Local (LIME) model interpretability integrated"
)
ax.text(2.0, 2.6, improvements, color='black', fontsize=10, ha='left', va='top', zorder=4)

# Section 4: KEY FINDING
ax.text(2.0, 1.2, "KEY FINDING", color='black', fontsize=12, fontweight='bold', ha='left', zorder=4)
finding = (
    "Random Forest achieved 86.24% test accuracy and 85.83% F1-score.\n"
    "Passive smartphone sensing is a highly viable, non-intrusive alternative to wearable bio-sensors."
)
ax.text(2.0, 0.8, finding, color='black', fontsize=10, ha='left', va='top', zorder=4)

plt.tight_layout()
plt.savefig('presentation_final_summary.png', bbox_inches='tight')
plt.close()

print("[SUCCESS] Presentation slides generated.")
