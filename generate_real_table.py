import pandas as pd
import pickle
import sys
import pandas.core.indexes
import matplotlib.pyplot as plt
import numpy as np

sys.modules['pandas.core.indexes.numeric'] = pandas.core.indexes.base

class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == 'pandas.core.indexes.numeric':
            module = 'pandas.core.indexes.base'
            if name in ['Int64Index', 'Float64Index', 'NumericIndex']:
                name = 'Index'
        return super().find_class(module, name)

DATA_PATH = r'c:\Users\DELL\OneDrive\Desktop\R and D\Stress-level-detection-main (1)\Stress-level-detection-main\PreprocessData\StudentLife\Aggregated\totalMatrix3600_selectfeatures.pkl'

with open(DATA_PATH, 'rb') as f:
    df = SafeUnpickler(f).load()

# Select a few columns that are easy to understand for the dataset table
selected_cols = []
for col in df.columns:
    if 'alarmclock' in col: selected_cols.append(col)
    if 'facebook' in col: selected_cols.append(col)
    if 'youtube' in col: selected_cols.append(col)
    if 'android.phone' in col: selected_cols.append(col)

selected_cols = selected_cols[:4] # Take first 4 readable apps
# Add 'level' if present
if 'level' in df.columns:
    target_col = 'level'
elif 'label' in df.columns:
    target_col = 'label'
else:
    target_col = df.columns[-1]

cols_to_extract = selected_cols + [target_col]
sample_df = df[cols_to_extract].head(6).copy()

# Rename for readability in the table
rename_dict = {}
for col in selected_cols:
    clean_name = col.split('.')[-1].replace('_totalRunning', '').capitalize()
    if clean_name == 'Free': clean_name = 'AlarmClock'
    if clean_name == 'Katana': clean_name = 'Facebook'
    if clean_name == 'Phone': clean_name = 'PhoneCalls'
    rename_dict[col] = f"{clean_name}_Runtime"
rename_dict[target_col] = 'Stress_Level'

sample_df.rename(columns=rename_dict, inplace=True)

# Replace target numeric levels with readable labels
def map_level(x):
    if x < 2: return "0 (Low)"
    elif x == 2: return "1 (Moderate)"
    else: return "2 (High)"

if 'Stress_Level' in sample_df.columns:
    sample_df['Stress_Level'] = sample_df['Stress_Level'].apply(map_level)

# Create figure and axis
fig, ax = plt.subplots(figsize=(10, 3.5))
ax.axis('off')
ax.axis('tight')

# Create the table
table = ax.table(cellText=sample_df.values, colLabels=sample_df.columns, loc='center', cellLoc='center')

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
plt.title("Table 4.1 Sample Dataset (StudentLife Real Data)", pad=20, fontweight='bold', fontfamily='serif', fontsize=14)

plt.tight_layout()
plt.savefig('c:/Users/DELL/OneDrive/Desktop/R and D/real_dataset_table.png', dpi=300, bbox_inches='tight')

# Also dump to markdown
print(sample_df.to_markdown(index=False))
