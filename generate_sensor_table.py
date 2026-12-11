import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Data derived from the user's provided screenshot
data = {
    "totalInstan": [22, 22, 25, 7, 3, 9],
    "avgFreq_w": [2437.00, 2736.59, 2699.64, 2433.43, 2430.33, 2427.00],
    "avgLevel_w": [-82.32, -82.86, -84.12, -78.71, -66.67, -69.00],
    "stdFreq_w": [20.82, 973.97, 916.78, 20.76, 27.54, 21.36],
    "stdLevel_w": [11.02, 11.17, 9.82, 9.93, 11.59, 25.33],
    "totalInstan_b": [2, 2, 1, 1, 1, 1],
    "avgLevel_b": [-83.00, -83.00, -67.00, -64.00, -64.00, -75.00],
    "stdLevel_b": [21.21, 21.21, 0.00, 0.00, 0.00, 0.00]
}

df = pd.DataFrame(data)

# Create figure and axis
fig, ax = plt.subplots(figsize=(11, 3.5))
ax.axis('off')
ax.axis('tight')

# Create the table
table = ax.table(cellText=df.values, colLabels=df.columns, loc='center', cellLoc='center')

# Style the table
table.auto_set_font_size(False)
table.set_fontsize(12)
table.scale(1.2, 1.8)

# Add header styling
for (row, col), cell in table.get_celld().items():
    if row == 0:
        cell.set_text_props(weight='bold', fontfamily='serif')
        cell.set_facecolor('#f2f2f2')
    else:
        cell.set_text_props(fontfamily='serif')

# Add title
plt.title("Table 4.1 Sample Dataset (StudentLife Wi-Fi & Bluetooth Features)", pad=20, fontweight='bold', fontfamily='serif', fontsize=14)

plt.tight_layout()
plt.savefig('c:/Users/DELL/OneDrive/Desktop/R and D/sensor_dataset_table.png', dpi=300, bbox_inches='tight')
