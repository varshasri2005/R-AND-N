import matplotlib.pyplot as plt
import pandas as pd

# Create sample data representing StudentLife features
data = {
    "Total_App_Usage (m)": [45.5, 120.3, 15.0, 85.2, 210.5, 30.1],
    "Active_App_Count": [12, 25, 5, 18, 34, 8],
    "WiFi_Stability": [0.85, 0.92, 0.45, 0.88, 0.95, 0.90],
    "Bluetooth_Count": [4, 12, 1, 8, 15, 2],
    "Activity_Level": [2.1, 1.5, 0.5, 1.8, 2.5, 0.2],
    "Stress_Level": ["1 (Moderate)", "2 (High)", "0 (Low)", "1 (Moderate)", "2 (High)", "0 (Low)"]
}

df = pd.DataFrame(data)

# Create figure and axis
fig, ax = plt.subplots(figsize=(10, 3))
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
plt.title("Table 4.1 Sample Dataset (StudentLife Passive Sensing)", pad=20, fontweight='bold', fontfamily='serif', fontsize=14)

plt.tight_layout()
plt.savefig('c:/Users/DELL/OneDrive/Desktop/R and D/sample_dataset_table.png', dpi=300, bbox_inches='tight')
