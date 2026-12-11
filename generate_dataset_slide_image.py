import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Set up the figure
fig, ax = plt.subplots(figsize=(12, 8), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_facecolor('#ffffff')
ax.axis('off')

# Title
plt.text(0.5, 0.95, "Dataset Description", fontsize=24, fontweight='bold', color='#000080', ha='center', va='top')

# Text block 1
text_1 = (
    "Dataset: StudentLife Dataset (3-Hour Temporal Window Matrix)\n"
    "Source: Dartmouth College / Standardized Open Dataset\n\n"
    "Description: A continuous passive smartphone sensing dataset capturing daily behavioral,\n"
    "activity, and environmental patterns mapped to student stress levels.\n\n"
    "Format: Serialized Pickle (.pkl) and Pandas DataFrames\n"
    "Key Attributes: eng_total_app_usage_time, eng_active_app_count, eng_wifi_signal_stability,\n"
    "eng_bluetooth_signal_stability, communication_app_launches, alarm_clock_settings."
)
plt.text(0.05, 0.85, text_1, fontsize=12, va='top', ha='left', color='#000000')

# Table Data
col_labels = ['Dataset Property', 'Details / Values']
table_vals = [
    ['Total Records', '~6,250 samples (after 3-hour window aggregation)'],
    ['Sensing Features', 'Top-500 optimized features (via ANOVA F-test)'],
    ['Target Classes', '2 levels (0: Normal/Low Stress, 1: High Stress)']
]

# Draw Table
table = plt.table(cellText=table_vals, colLabels=col_labels, loc='center', cellLoc='center',
                  bbox=[0.1, 0.35, 0.8, 0.25])
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1, 1.5)

# Styling the table
for (row, col), cell in table.get_celld().items():
    cell.set_edgecolor('#cccccc')
    if row == 0:
        cell.set_facecolor('#4472C4')
        cell.get_text().set_color('white')
        cell.get_text().set_fontweight('bold')
    else:
        cell.set_facecolor('#f2f2f2')

# Text block 2
text_2 = (
    "Observation:\n"
    "By restructuring the raw continuous sensing data into 3-hour consecutive windows, the model\n"
    "effectively captures temporal contextual trends. The dataset was balanced using SMOTE, and\n"
    "multi-class scores were mapped to a high-stability binary target for precise prediction."
)
plt.text(0.05, 0.25, text_2, fontsize=12, va='top', ha='left', color='#000000')

# Save the image
plt.tight_layout()
plt.savefig('dataset_description_correct.png', bbox_inches='tight', dpi=300)
print("[SUCCESS] Image saved as dataset_description_correct.png")
