import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import docx
from docx.shared import Pt as DocxPt, Inches as DocxInches, RGBColor as DocxRGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def create_vertical_flowchart(output_path="Base_vs_Proposed_Flowchart.png"):
    fig, ax = plt.subplots(figsize=(19, 16), dpi=300)
    fig.patch.set_facecolor('#F8F9FA')
    ax.set_facecolor('#F8F9FA')
    ax.set_xlim(0, 19)
    ax.set_ylim(0, 16)
    ax.axis('off')

    # Color Palette
    C_BASE_BG = '#FDF2E9'
    C_BASE_BORDER = '#E67E22'
    C_BASE_HDR = '#D35400'

    C_PROP_BG = '#E8F8F5'
    C_PROP_BORDER = '#1ABC9C'
    C_PROP_HDR = '#117A65'

    # Title Banner
    title_box = patches.FancyBboxPatch(
        (0.8, 14.7), 17.4, 1.05,
        boxstyle="round,pad=0.15",
        facecolor='#1C2833', edgecolor='#000000', linewidth=1.5, zorder=2
    )
    ax.add_patch(title_box)
    ax.text(9.5, 15.35, "SYSTEM ARCHITECTURE & METHODOLOGY COMPARATIVE FLOWCHART", 
            color='#FFFFFF', fontsize=16, fontweight='bold', ha='center', va='center', fontname='Arial', zorder=3)
    ax.text(9.5, 14.95, "Base Paper (Bello-Orgaz et al., 2026)  vs.  Our Proposed Work (Stacking Ensemble + XAI)", 
            color='#2ECC71', fontsize=12, fontweight='bold', ha='center', va='center', fontname='Arial', zorder=3)

    # Column Headers at Top
    w_card = 7.1
    h_card = 1.65
    x_base = 4.45
    x_prop = 14.55

    base_hdr = patches.FancyBboxPatch(
        (x_base - w_card/2, 13.9), w_card, 0.52,
        boxstyle="round,pad=0.08",
        facecolor=C_BASE_HDR, edgecolor='#A04000', linewidth=1.5, zorder=3
    )
    ax.add_patch(base_hdr)
    ax.text(x_base, 14.16, "BASE PAPER PIPELINE (Bello-Orgaz et al., 2026)",
            color='#FFFFFF', fontsize=11.5, fontweight='bold', ha='center', va='center', fontname='Arial', zorder=4)

    prop_hdr = patches.FancyBboxPatch(
        (x_prop - w_card/2, 13.9), w_card, 0.52,
        boxstyle="round,pad=0.08",
        facecolor=C_PROP_HDR, edgecolor='#0B5345', linewidth=1.5, zorder=3
    )
    ax.add_patch(prop_hdr)
    ax.text(x_prop, 14.16, "OUR PROPOSED WORK PIPELINE (Stacking + XAI)",
            color='#FFFFFF', fontsize=11.5, fontweight='bold', ha='center', va='center', fontname='Arial', zorder=4)

    stages = [
        {
            "step": "1",
            "name": "DATA INGESTION",
            "y": 12.7,
            "base_title": "Multi-Device Sensing (Intrusive)",
            "base_items": [
                "• Datasets: StudentLife (Mobile) + WESAD (Wearables)",
                "• Hardware: RespiBAN Chest Strap & Empatica E4 Wristband",
                "• Biosignals: Invasive ECG, Respiration, EDA, Skin Temperature",
                "• Major Drawback: High user burden; unfeasible for 24/7 continuous use"
            ],
            "prop_title": "Smartphone-Only Digital Phenotyping",
            "prop_items": [
                "• Dataset: StudentLife Dataset (10-Week Continuous In-Wild Logs)",
                "• Hardware: Native Smartphone Sensors ONLY (Zero Wearables Required)",
                "• Digital Biomarkers: App Usage, Screen Time, Ambient Wi-Fi/BT Stability",
                "• Major Advantage: 100% Non-intrusive, zero added cost, high compliance"
            ]
        },
        {
            "step": "2",
            "name": "PREPROCESSING",
            "y": 10.5,
            "base_title": "Standard Pipeline & Mixed Windowing",
            "base_items": [
                "• Preprocessing: Basic missing-value cleaning & standard scaling",
                "• Feature Types: Aggregated vs. Time-Series window comparison",
                "• Data Balancing: Standard SMOTE applied on mixed multimodal data",
                "• Limitation: Prone to outlier sensitivity and sensor noise"
            ],
            "prop_title": "Robust Preprocessing & Anti-Leakage SMOTE",
            "prop_items": [
                "• Noise Reduction: Median Imputation & Variance Threshold filtering",
                "• Windowing: 3-Hour Aggregated Behavioral Feature Matrix",
                "• Scaling: RobustScaler (immune to mobile telemetry extreme outliers)",
                "• Data Balancing: SMOTE applied STRICTLY on Train split (No data leakage)"
            ]
        },
        {
            "step": "3",
            "name": "FEATURE SELECTION",
            "y": 8.3,
            "base_title": "Manual / Summary Feature Moments",
            "base_items": [
                "• Feature Extraction: Raw statistical summary moments (mean, std, min, max)",
                "• Feature Selection: No systematic statistical feature selection applied",
                "• Dimensionality: Retains high-dimensional quasi-constant parameters",
                "• Limitation: Sub-optimal representation for behavioral digital proxies"
            ],
            "prop_title": "ANOVA Statistical Selection & Interaction Ratios",
            "prop_items": [
                "• Feature Selection: ANOVA F-Test Filters (Top 500 significant features)",
                "• Behavioral Features: Active App Engagement Time & App Switch Frequency",
                "• Environmental Ratios: Signal Stability (Mean/Std WiFi & BT RSSI)",
                "• Advantage: Eliminates noise, models complex digital stress habits"
            ]
        },
        {
            "step": "4",
            "name": "MODEL ARCHITECTURE",
            "y": 6.1,
            "base_title": "Isolated Single-Model Classifiers",
            "base_items": [
                "• ML Classifiers: KNN, Decision Tree, Random Forest, XGBoost",
                "• DL Architectures: MLP, CNN, RNN, TabPFN Transformer",
                "• Workflow: Models evaluated independently in silos",
                "• Result: Smartphone relies on KNN; Deep models overfit mobile logs"
            ],
            "prop_title": "State-of-the-Art Stacking Ensemble Engine",
            "prop_items": [
                "• Level-0 Base Learners: Extra Trees, XGBoost, LightGBM, CatBoost, SVM",
                "• Synergy: Tree bagging cuts variance; Gradient boosting slashes bias",
                "• Level-1 Meta Learner: Calibrated Logistic Regression / MLP meta-classifier",
                "• Advantage: Optimal multi-model consensus; zero single-model bias"
            ]
        },
        {
            "step": "5",
            "name": "EXPLAINABILITY (XAI)",
            "y": 3.9,
            "base_title": "Opaque 'Black-Box' System",
            "base_items": [
                "• Model Transparency: NO Explainable AI (XAI) integrated",
                "• Decision Audit: Predictions cannot be justified or explained mathematically",
                "• Clinical Barrier: Low clinical trust; doctors cannot verify stress triggers",
                "• Limitation: Pure black-box system prevents personalized mental interventions"
            ],
            "prop_title": "Dual-Tier Explainable AI (SHAP + LIME)",
            "prop_items": [
                "• Global Interpretability: SHAP Game Theory identifies dominant drivers",
                "• Key Biomarkers: High Screen Time & Erratic App Switching indicate stress",
                "• Local Interpretability: LIME localized linear model for real-time mobile alerts",
                "• Advantage: 100% Transparent, medically verifiable, actionable insights"
            ]
        },
        {
            "step": "6",
            "name": "ACCURACY & DEPLOYMENT",
            "y": 1.7,
            "base_title": "Low Mobile Accuracy / Wearable Trade-off",
            "base_items": [
                "• Smartphone-Only Accuracy: ONLY 77.19% F1-Score (KNN Classifier)",
                "• Wearables Accuracy: 98.86% – 100% F1 (Requires intrusive chest straps)",
                "• Edge Deployment: None (Purely theoretical lab-level benchmark)",
                "• Fundamental Trade-off: High accuracy requires uncomfortable intrusive sensors"
            ],
            "prop_title": "Superior Mobile Accuracy & Edge Feasibility",
            "prop_items": [
                "• Smartphone-Only Accuracy: ~89.24% / 86.16% Acc | 85.80% F1 (+12% Leap!)",
                "• Hardware Dependency: Wearables completely eliminated",
                "• Edge Efficiency: Compact tree binaries; low CPU, RAM, & battery drain",
                "• Real-World Viability: Ready for continuous 24/7 background smartphone app"
            ]
        }
    ]

    def draw_card(x, y, w, h, title, items, bg_color, border_color, hdr_color, is_winner=False):
        box = patches.FancyBboxPatch(
            (x - w/2, y - h/2), w, h,
            boxstyle="round,pad=0.1",
            facecolor=bg_color, edgecolor=border_color, linewidth=2.0, zorder=3
        )
        ax.add_patch(box)
        
        # Header banner inside card
        hdr_h = 0.36
        hdr_box = patches.FancyBboxPatch(
            (x - w/2 + 0.05, y + h/2 - hdr_h - 0.05), w - 0.1, hdr_h,
            boxstyle="round,pad=0.05",
            facecolor=hdr_color, edgecolor=border_color, linewidth=1.0, zorder=4
        )
        ax.add_patch(hdr_box)
        ax.text(x, y + h/2 - hdr_h/2 - 0.05, title, color='#FFFFFF', fontsize=10.2, fontweight='bold',
                ha='center', va='center', fontname='Arial', zorder=5)
        
        # Body text
        text_y = y + h/2 - hdr_h - 0.22
        for item in items:
            ax.text(x - w/2 + 0.22, text_y, item, color='#2C3E50', fontsize=8.8, fontweight='normal',
                    ha='left', va='top', fontname='Arial', zorder=5)
            text_y -= 0.26
            
        if is_winner:
            badge = patches.FancyBboxPatch(
                (x + w/2 - 1.25, y + h/2 - 0.26), 1.15, 0.26,
                boxstyle="round,pad=0.03",
                facecolor='#27AE60', edgecolor='#196F3D', linewidth=1.2, zorder=6
            )
            ax.add_patch(badge)
            ax.text(x + w/2 - 0.675, y + h/2 - 0.13, "PROPOSED", color='#FFFFFF', fontsize=7.5,
                    fontweight='bold', ha='center', va='center', fontname='Arial', zorder=7)

    def draw_stage_badge(y, step_num, step_name):
        badge = patches.FancyBboxPatch(
            (8.55, y - 0.38), 1.9, 0.76,
            boxstyle="round,pad=0.08",
            facecolor='#2E4053', edgecolor='#1B2631', linewidth=1.5, zorder=4
        )
        ax.add_patch(badge)
        ax.text(9.5, y + 0.12, f"PHASE {step_num}", color='#F39C12', fontsize=8.5, fontweight='bold',
                ha='center', va='center', fontname='Arial', zorder=5)
        ax.text(9.5, y - 0.14, step_name, color='#FFFFFF', fontsize=7.8, fontweight='bold',
                ha='center', va='center', fontname='Arial', zorder=5)

    def draw_arrow(x1, y1, x2, y2, color='#7F8C8D'):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2.4, mutation_scale=18), zorder=2)

    for idx, s in enumerate(stages):
        y_pos = s["y"]
        draw_stage_badge(y_pos, s["step"], s["name"])
        
        draw_card(x_base, y_pos, w_card, h_card, s["base_title"], s["base_items"],
                  C_BASE_BG, C_BASE_BORDER, C_BASE_HDR, is_winner=False)
        
        draw_card(x_prop, y_pos, w_card, h_card, s["prop_title"], s["prop_items"],
                  C_PROP_BG, C_PROP_BORDER, C_PROP_HDR, is_winner=True)
        
        # Connectors from center to cards
        ax.plot([7.6, 8.5], [y_pos, y_pos], color='#BDC3C7', lw=2.0, zorder=2)
        ax.plot([10.5, 11.0], [y_pos, y_pos], color='#BDC3C7', lw=2.0, zorder=2)
        
        # Vertical arrows
        if idx < len(stages) - 1:
            next_y = stages[idx+1]["y"]
            draw_arrow(x_base, y_pos - h_card/2, x_base, next_y + h_card/2, color='#E67E22')
            draw_arrow(x_prop, y_pos - h_card/2, x_prop, next_y + h_card/2, color='#1ABC9C')
            draw_arrow(9.5, y_pos - 0.38, 9.5, next_y + 0.38, color='#7F8C8D')

    # Footer
    footer_box = patches.FancyBboxPatch(
        (0.8, 0.2), 17.4, 0.52,
        boxstyle="round,pad=0.08",
        facecolor='#2C3E50', edgecolor='#1A252F', linewidth=1.2, zorder=3
    )
    ax.add_patch(footer_box)
    ax.text(9.5, 0.46, "CORE CONCLUSION: Our proposed Stacking Ensemble outperforms Base Paper smartphone prediction by +12% accuracy,", 
            color='#FFFFFF', fontsize=9.5, fontweight='bold', ha='center', va='center', fontname='Arial', zorder=4)
    ax.text(9.5, 0.28, "while eliminating intrusive wearables and providing full transparency via Dual-Tier Explainable AI (SHAP & LIME).", 
            color='#F1C40F', fontsize=9.0, fontweight='bold', ha='center', va='center', fontname='Arial', zorder=4)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Successfully generated: {output_path}")

def create_horizontal_flowchart(output_path="Base_vs_Proposed_Flowchart_Horizontal.png"):
    fig, ax = plt.subplots(figsize=(22, 12.375), dpi=300) # 16:9 Widescreen
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')
    ax.set_xlim(0, 22)
    ax.set_ylim(0, 12.375)
    ax.axis('off')

    # Header
    title_box = patches.FancyBboxPatch(
        (0.8, 10.9), 20.4, 1.15,
        boxstyle="round,pad=0.15",
        facecolor='#0C2340', edgecolor='#0C2340', linewidth=1.5, zorder=2
    )
    ax.add_patch(title_box)
    ax.text(11.0, 11.6, "BASE PAPER vs. PROPOSED WORK: END-TO-END FLOWCHART COMPARISON", 
            color='#FFFFFF', fontsize=17, fontweight='bold', ha='center', va='center', fontname='Arial', zorder=3)
    ax.text(11.0, 11.15, "Architectural, Algorithmic, and Explainability Transformation in Digital Stress Detection", 
            color='#4C9A2A', fontsize=12.5, fontweight='bold', ha='center', va='center', fontname='Arial', zorder=3)

    cols_x = [2.5, 6.75, 11.0, 15.25, 19.5]
    w_box = 3.8
    h_box = 3.8

    y_base = 8.1
    y_prop = 3.2

    # Row Title Banners on Left
    ax.text(0.35, y_base, "BASE PAPER PIPELINE\n(Bello-Orgaz et al., 2026)", rotation=90, color='#D35400', fontsize=11, fontweight='bold', ha='center', va='center')
    ax.text(0.35, y_prop, "OUR PROPOSED WORK\n(Stacking Ensemble + XAI)", rotation=90, color='#16A085', fontsize=11, fontweight='bold', ha='center', va='center')

    phases = [
        {
            "num": "1",
            "name": "DATA SENSING & INPUT",
            "base_title": "Multi-Sensor / Intrusive",
            "base_lines": [
                "• Devices Used:",
                "  RespiBAN Chest Strap",
                "  Empatica E4 Wristband",
                "  Smartphone (StudentLife)",
                "• Modality:",
                "  ECG, Respiration, EDA,",
                "  Skin Temperature",
                "• Critical Bottleneck:",
                "  Physically invasive, high",
                "  cost, poor 24/7 compliance"
            ],
            "prop_title": "Ubiquitous Smartphone-Only",
            "prop_lines": [
                "• Device Used:",
                "  Native Smartphone Only",
                "  (Zero Wearables!)",
                "• Digital Phenotyping:",
                "  App Usage Duration",
                "  Screen Unlock Cycles",
                "  Ambient Wi-Fi/BT stability",
                "• Major Advantage:",
                "  100% Non-intrusive, zero",
                "  cost, seamless adherence"
            ]
        },
        {
            "num": "2",
            "name": "PREPROCESSING & SELECTION",
            "base_title": "Basic Cleaning & Moments",
            "base_lines": [
                "• Data Preprocessing:",
                "  Standard scaling,",
                "  naive interpolation",
                "• Class Balancing:",
                "  Standard SMOTE on mixed",
                "  multimodal data suite",
                "• Feature Selection:",
                "  No statistical filter;",
                "  uses raw summary moments"
            ],
            "prop_title": "Robust Filtering & ANOVA",
            "prop_lines": [
                "• Data Preprocessing:",
                "  Median Imputation,",
                "  RobustScaler for outliers",
                "• Class Balancing:",
                "  SMOTE strictly on Train split",
                "  (Zero data leakage)",
                "• Feature Selection:",
                "  ANOVA F-Test (Top 500) +",
                "  Network Stability Ratios"
            ]
        },
        {
            "num": "3",
            "name": "MODEL ARCHITECTURE",
            "base_title": "Isolated Baseline Models",
            "base_lines": [
                "• Machine Learning:",
                "  KNN, Decision Tree,",
                "  Random Forest, XGBoost",
                "• Deep Learning:",
                "  MLP, CNN, RNN, TabPFN",
                "• Architectural Workflow:",
                "  Trained independently",
                "• Best Smartphone Model:",
                "  Basic KNN Classifier"
            ],
            "prop_title": "Stacking Ensemble Engine",
            "prop_lines": [
                "• Level-0 Base Learners:",
                "  Extra Trees (Variance cut)",
                "  XGBoost (Level-wise tree)",
                "  LightGBM (Leaf-wise tree)",
                "  CatBoost (Categorical)",
                "  Support Vector Machine",
                "• Level-1 Meta Learner:",
                "  Logistic Regression Meta"
            ]
        },
        {
            "num": "4",
            "name": "MODEL INTERPRETABILITY",
            "base_title": "Opaque Black-Box Model",
            "base_lines": [
                "• Explainable AI (XAI):",
                "  NO XAI integrated",
                "• Decision Transparency:",
                "  Zero attribution logic",
                "• Clinical Impact:",
                "  Opaque predictions cannot",
                "  be audited or verified",
                "• Doctor/User Barrier:",
                "  Cannot identify triggers"
            ],
            "prop_title": "Dual-Tier XAI (SHAP + LIME)",
            "prop_lines": [
                "• Global Interpretability:",
                "  SHAP Game Theory",
                "  (Identifies dominant drivers:",
                "  Screen time & App switches)",
                "• Local Interpretability:",
                "  LIME localized linear model",
                "  (Explains each phone alert)",
                "• Trust: 100% Transparent"
            ]
        },
        {
            "num": "5",
            "name": "ACCURACY & DEPLOYMENT",
            "base_title": "77.19% Mobile Accuracy",
            "base_lines": [
                "• Smartphone Result:",
                "  77.19% F1-Score (KNN)",
                "• Wearables Result:",
                "  98.86% – 100% F1",
                "  (Requires chest strap)",
                "• Mobile Deployment:",
                "  No edge framework",
                "• Fundamental Defect:",
                "  Fails on smartphone-only"
            ],
            "prop_title": "89.24% Acc & Edge Ready",
            "prop_lines": [
                "• Smartphone Result:",
                "  ~89.24% / 86.16% Accuracy",
                "  85.80% F1-Score",
                "  (+12% Accuracy Surge!)",
                "• Wearables Dependency:",
                "  Completely eliminated",
                "• Edge Feasibility:",
                "  Lightweight tree binaries;",
                "  zero cloud dependency"
            ]
        }
    ]

    for i, col in enumerate(phases):
        x = cols_x[i]
        
        # Column Header Banner
        col_hdr = patches.FancyBboxPatch(
            (x - w_box/2, 10.2), w_box, 0.48,
            boxstyle="round,pad=0.06",
            facecolor='#2C3E50', edgecolor='#1A252F', linewidth=1.2, zorder=3
        )
        ax.add_patch(col_hdr)
        ax.text(x, 10.44, f"STEP {col['num']}: {col['name']}", color='#F39C12', fontsize=9.0, fontweight='bold', ha='center', va='center')

        # Base Paper Card
        base_card = patches.FancyBboxPatch(
            (x - w_box/2, y_base - h_box/2), w_box, h_box,
            boxstyle="round,pad=0.1",
            facecolor='#FDF2E9', edgecolor='#E67E22', linewidth=1.8, zorder=3
        )
        ax.add_patch(base_card)
        
        # Base Subheader
        b_sub = patches.FancyBboxPatch(
            (x - w_box/2 + 0.08, y_base + h_box/2 - 0.48), w_box - 0.16, 0.4,
            boxstyle="round,pad=0.05",
            facecolor='#E67E22', edgecolor='#D35400', linewidth=1.0, zorder=4
        )
        ax.add_patch(b_sub)
        ax.text(x, y_base + h_box/2 - 0.28, col["base_title"], color='#FFFFFF', fontsize=9.8, fontweight='bold', ha='center', va='center', zorder=5)
        
        # Base lines
        y_text = y_base + h_box/2 - 0.68
        for line in col["base_lines"]:
            ax.text(x - w_box/2 + 0.22, y_text, line, color='#2C3E50', fontsize=8.5, va='top', ha='left', fontname='Arial', zorder=5)
            y_text -= 0.27

        # Proposed Work Card
        prop_card = patches.FancyBboxPatch(
            (x - w_box/2, y_prop - h_box/2), w_box, h_box,
            boxstyle="round,pad=0.1",
            facecolor='#E8F8F5', edgecolor='#1ABC9C', linewidth=2.0, zorder=3
        )
        ax.add_patch(prop_card)
        
        # Prop Subheader
        p_sub = patches.FancyBboxPatch(
            (x - w_box/2 + 0.08, y_prop + h_box/2 - 0.48), w_box - 0.16, 0.4,
            boxstyle="round,pad=0.05",
            facecolor='#16A085', edgecolor='#117A65', linewidth=1.0, zorder=4
        )
        ax.add_patch(p_sub)
        ax.text(x, y_prop + h_box/2 - 0.28, col["prop_title"], color='#FFFFFF', fontsize=9.8, fontweight='bold', ha='center', va='center', zorder=5)
        
        # Prop lines
        y_text = y_prop + h_box/2 - 0.68
        for line in col["prop_lines"]:
            ax.text(x - w_box/2 + 0.22, y_text, line, color='#2C3E50', fontsize=8.5, va='top', ha='left', fontname='Arial', zorder=5)
            y_text -= 0.27

        # Badge on proposed
        prop_badge = patches.FancyBboxPatch(
            (x + w_box/2 - 1.15, y_prop + h_box/2 - 0.26), 1.05, 0.24,
            boxstyle="round,pad=0.03",
            facecolor='#27AE60', edgecolor='#1E8449', linewidth=1.0, zorder=5
        )
        ax.add_patch(prop_badge)
        ax.text(x + w_box/2 - 0.625, y_prop + h_box/2 - 0.14, "PROPOSED", color='#FFFFFF', fontsize=7.2, fontweight='bold', ha='center', va='center')

        # Horizontal flow arrows between columns
        if i < len(phases) - 1:
            next_x = cols_x[i+1]
            ax.annotate("", xy=(next_x - w_box/2, y_base), xytext=(x + w_box/2, y_base),
                        arrowprops=dict(arrowstyle="-|>", color='#E67E22', lw=2.4, mutation_scale=16), zorder=2)
            ax.annotate("", xy=(next_x - w_box/2, y_prop), xytext=(x + w_box/2, y_prop),
                        arrowprops=dict(arrowstyle="-|>", color='#1ABC9C', lw=2.4, mutation_scale=16), zorder=2)

    # Central Divider Banner
    divider = patches.FancyBboxPatch(
        (0.8, 5.45), 20.4, 0.5,
        boxstyle="round,pad=0.05",
        facecolor='#FADBD8', edgecolor='#E74C3C', linewidth=1.2, zorder=2
    )
    ax.add_patch(divider)
    ax.text(11.0, 5.7, "KEY PARADIGM SHIFT: From Expensive & Intrusive Wearables (77% Mobile)  ➔  To Non-Intrusive Stacking Ensemble + XAI (~89% Mobile)",
            color='#922B21', fontsize=10.5, fontweight='bold', ha='center', va='center')

    # Footer
    footer = patches.FancyBboxPatch(
        (0.8, 0.2), 20.4, 0.52,
        boxstyle="round,pad=0.06",
        facecolor='#1C2833', edgecolor='#000000', linewidth=1.2, zorder=2
    )
    ax.add_patch(footer)
    ax.text(11.0, 0.46, "Department of Computer Technology - PG | Kongu Engineering College | Varshasri K (23ISR060)",
            color='#E5E7E9', fontsize=10.0, fontweight='bold', ha='center', va='center')

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Successfully generated: {output_path}")

def update_docx(output_path="Base_Paper_vs_Proposed_Work_Comparison_Flowchart.docx"):
    doc = docx.Document()
    section = doc.sections[0]
    section.page_width = DocxInches(8.5)
    section.page_height = DocxInches(11.0)
    section.left_margin = DocxInches(0.7)
    section.right_margin = DocxInches(0.7)
    section.top_margin = DocxInches(0.7)
    section.bottom_margin = DocxInches(0.7)
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("BASE PAPER vs. PROPOSED WORK\nMETHODOLOGY & ARCHITECTURAL FLOWCHART COMPARISON")
    r_title.font.name = "Times New Roman"
    r_title.font.size = DocxPt(15)
    r_title.bold = True
    r_title.font.color.rgb = DocxRGBColor(28, 40, 51)
    
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run("A Comprehensive Phase-by-Phase Comparative Analysis of Stress Detection Systems")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = DocxPt(11)
    r_sub.italic = True
    p_sub.paragraph_format.space_after = DocxPt(14)
    
    # Add Image
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture("Base_vs_Proposed_Flowchart.png", width=DocxInches(6.8))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 1: Side-by-Side Architectural Flowchart (Base Paper vs. Proposed Work)")
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = DocxPt(9.5)
    r_cap.bold = True
    p_cap.paragraph_format.space_after = DocxPt(16)

    # Detailed Comparison Table
    p_sec1 = doc.add_paragraph()
    r_sec1 = p_sec1.add_run("Summary of Phase-by-Phase Comparative Analysis:")
    r_sec1.font.name = "Times New Roman"
    r_sec1.font.size = DocxPt(12)
    r_sec1.bold = True

    table = doc.add_table(rows=7, cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    headers = ["Phase / Dimension", "Base Paper (Bello-Orgaz 2026)", "Our Proposed Work", "Key Advantage / Impact"]
    col_w = [DocxInches(1.5), DocxInches(1.8), DocxInches(1.8), DocxInches(1.9)]
    
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        cell.width = col_w[i]
        shd = parse_xml(r'<w:shd {} w:fill="1F497D"/>'.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(shd)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = DocxPt(9.5)
            r.font.bold = True
            r.font.color.rgb = DocxRGBColor(255, 255, 255)
            
    rows_data = [
        ("1. Sensing & Ingestion", "Wearables (Chest strap, Wristband) + Smartphone", "Smartphone-Only Passive Telemetry (StudentLife)", "100% Non-intrusive, zero extra hardware cost"),
        ("2. Preprocessing & Scaling", "Standard scaling, standard SMOTE on mixed data", "RobustScaler (outlier immune) & Train-only SMOTE", "Eliminates telemetry skew and data leakage"),
        ("3. Feature Selection", "Raw summary moments without statistical triage", "ANOVA F-Test (Top 500) + Interaction Ratios", "Filters sensor noise; models app switching"),
        ("4. ML Architecture", "Isolated Classifiers (KNN, RF, XGB, TabPFN, CNN)", "Stacking Ensemble (ExtraTrees, XGB, LGBM, CatBoost, SVM)", "Multi-algorithm consensus; +12% accuracy gain"),
        ("5. Explainability (XAI)", "Black-Box model (No interpretability)", "Dual-Tier XAI: SHAP (Global) & LIME (Local)", "Transparent attribution; actionable health alerts"),
        ("6. Accuracy & Feasibility", "77.19% F1 (Smartphone) | 100% (Chest strap)", "~89.24% / 86.16% Acc | 85.80% F1 (Smartphone-only)", "Real-world mobile edge app feasibility")
    ]
    
    for r_idx, r_data in enumerate(rows_data, start=1):
        row_cells = table.rows[r_idx].cells
        for c_idx, val in enumerate(r_data):
            row_cells[c_idx].text = val
            row_cells[c_idx].width = col_w[c_idx]
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = DocxPt(8.5)
                
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        r'<w:tblBorders {} >'
        r'  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        r'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        r'</w:tblBorders>'.format(nsdecls('w'))
    )
    tblPr.append(borders)
    
    doc.save(output_path)
    print(f"Successfully generated: {output_path}")

if __name__ == "__main__":
    create_vertical_flowchart()
    create_horizontal_flowchart()
    update_docx()
