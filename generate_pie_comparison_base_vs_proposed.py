import matplotlib.pyplot as plt
import numpy as np

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'

# Create Side-by-Side Pie Chart Comparison
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6.8), dpi=300)

# 1. Base Paper Modalities (Intrusive Wearables + Phone)
base_labels = [
    'Empatica E4 Wristband\n(PPG, EDA, Temp, Accel)',
    'RespiBAN Chest Strap\n(ECG, Respiration)',
    'Smartphone Sensor Logs\n(Basic Telemetry)'
]
base_sizes = [45.0, 40.0, 15.0]
base_colors = ['#E11D48', '#FB7185', '#CBD5E1']
base_explode = (0.05, 0.05, 0.0)

wedges1, texts1, autotexts1 = ax1.pie(
    base_sizes,
    explode=base_explode,
    labels=base_labels,
    autopct='%1.1f%%',
    startangle=140,
    colors=base_colors,
    pctdistance=0.72,
    wedgeprops=dict(width=0.48, edgecolor='white', linewidth=2.5),
    textprops=dict(fontsize=10.5, fontweight='bold', color='#1E293B')
)
for autotext in autotexts1:
    autotext.set_color('white')
    autotext.set_fontsize(11)
    autotext.set_fontweight('bold')

ax1.text(0, 0, '85% Intrusive\nWearables\n(High Cost)', ha='center', va='center', fontsize=11.5, fontweight='bold', color='#881337')
ax1.set_title('(A) Base Paper: Data Acquisition Modalities\n(Bello-Orgaz et al., 2026)', fontsize=13, fontweight='bold', color='#0F172A', pad=15)

# 2. Proposed Work Modalities (100% Smartphone Passive Phenotyping)
prop_labels = [
    'Screen Interaction Dynamics\n(Unlock count, Screen On/Off)',
    'Application Usage Patterns\n(Social, Utilities, Duration)',
    'Ambient Network Stability\n(WiFi RSSI, AP Switches)',
    'Contextual Audio Activity\n(Speech vs Silence Inferences)'
]
prop_sizes = [32.0, 28.0, 25.0, 15.0]
prop_colors = ['#4F46E5', '#06B6D4', '#10B981', '#F59E0B']
prop_explode = (0.05, 0.02, 0.02, 0.02)

wedges2, texts2, autotexts2 = ax2.pie(
    prop_sizes,
    explode=prop_explode,
    labels=prop_labels,
    autopct='%1.1f%%',
    startangle=140,
    colors=prop_colors,
    pctdistance=0.72,
    wedgeprops=dict(width=0.48, edgecolor='white', linewidth=2.5),
    textprops=dict(fontsize=10.5, fontweight='bold', color='#1E293B')
)
for autotext in autotexts2:
    autotext.set_color('white')
    autotext.set_fontsize(11)
    autotext.set_fontweight('bold')

ax2.text(0, 0, '100% Passive\nSmartphone\n(Zero Wearable)', ha='center', va='center', fontsize=11.5, fontweight='bold', color='#064E3B')
ax2.set_title('(B) Proposed Work: Passive Sensing Modalities\n(Zero User Burden & Zero Extra Hardware)', fontsize=13, fontweight='bold', color='#0F172A', pad=15)

plt.suptitle('Sensing Modality Breakdown: Base Paper vs. Proposed Work', fontsize=15, fontweight='bold', y=0.98, color='#0F172A')
plt.tight_layout()
chart_path = 'c:/Users/DELL/OneDrive/Desktop/R and D/side_by_side_pie_comparison.png'
plt.savefig(chart_path, dpi=300)
plt.close()
print("Saved side-by-side pie comparison to:", chart_path)
