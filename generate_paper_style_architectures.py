import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

def draw_box(ax, x, y, width, height, title, subtitle):
    box = mpatches.Rectangle(
        (x - width/2, y - height/2), width, height,
        edgecolor='black', facecolor='white', lw=3.0
    )
    ax.add_patch(box)
    
    ax.text(
        x, y + 0.15, title.upper(),
        ha='center', va='center', fontsize=20, weight='bold', fontfamily='serif'
    )
    
    ax.text(
        x, y - 0.25, f"({subtitle})",
        ha='center', va='center', fontsize=16, weight='bold', fontfamily='serif'
    )

def draw_straight_arrow(ax, x, y_start, y_end):
    ax.annotate(
        "", xy=(x, y_end), xytext=(x, y_start),
        arrowprops=dict(arrowstyle="-|>", color="black", lw=3.0, mutation_scale=25)
    )

def draw_merge_arrow(ax, x1, x2, x_target, y_start, y_end, y_mid):
    ax.plot([x1, x1], [y_start, y_mid], color='black', lw=3.0)
    ax.plot([x2, x2], [y_start, y_mid], color='black', lw=3.0)
    ax.plot([x1, x2], [y_mid, y_mid], color='black', lw=3.0)
    ax.annotate(
        "", xy=(x_target, y_end), xytext=(x_target, y_mid),
        arrowprops=dict(arrowstyle="-|>", color="black", lw=3.0, mutation_scale=25)
    )

def draw_split_arrow(ax, x_source, x1, x2, y_start, y_end, y_mid):
    ax.plot([x_source, x_source], [y_start, y_mid], color='black', lw=3.0)
    ax.plot([x1, x2], [y_mid, y_mid], color='black', lw=3.0)
    ax.annotate(
        "", xy=(x1, y_end), xytext=(x1, y_mid),
        arrowprops=dict(arrowstyle="-|>", color="black", lw=3.0, mutation_scale=25)
    )
    ax.annotate(
        "", xy=(x2, y_end), xytext=(x2, y_mid),
        arrowprops=dict(arrowstyle="-|>", color="black", lw=3.0, mutation_scale=25)
    )

def generate_bw_architecture(model_name, nodes_data, filename):
    fig, ax = plt.subplots(figsize=(10, 14))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 15)
    ax.axis('off')

    width = 4.8
    height = 1.1

    for i in range(1, 11):
        x = nodes_data[i]['x']
        y = nodes_data[i]['y']
        draw_box(ax, x, y, width, height, nodes_data[i]['title'], nodes_data[i]['subtitle'])

    draw_straight_arrow(ax, 2.5, 12.4, 11.6)  
    draw_straight_arrow(ax, 7.5, 12.4, 11.6) 
    draw_straight_arrow(ax, 5.0, 8.4, 7.6)   
    draw_straight_arrow(ax, 5.0, 2.4, 1.6)   

    draw_merge_arrow(ax, x1=2.5, x2=7.5, x_target=5.0, y_start=10.4, y_end=9.6, y_mid=10.0) 
    draw_merge_arrow(ax, x1=2.5, x2=7.5, x_target=5.0, y_start=4.4, y_end=3.6, y_mid=4.0)   

    draw_split_arrow(ax, x_source=5.0, x1=2.5, x2=7.5, y_start=6.4, y_end=5.6, y_mid=6.0)   

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()

coords = {
    1: (2.5, 13), 2: (7.5, 13),
    3: (2.5, 11), 4: (7.5, 11),
    5: (5.0, 9),
    6: (5.0, 7),
    7: (2.5, 5),  8: (7.5, 5),
    9: (5.0, 3),
    10: (5.0, 1)
}

models = {
    "LightGBM": {
        1: ("Sensor Data", "Preprocessed Behaviors"),
        2: ("App Usage Data", "Categorical & Continuous"),
        3: ("Histogram Binning", "Quantization of Data"),
        4: ("Categorical Handling", "Discrete Encoding"),
        5: ("Gradient-Based Sampling", "Filter Instances by Gradient"),
        6: ("Exclusive Bundling", "Dimensionality Reduction"),
        7: ("Leaf-Wise Growth", "Minimize Target Loss"),
        8: ("Boosting Objective", "Sequential Correction"),
        9: ("Optimized Trees", "Aggregated Weak Learners"),
        10: ("Stress Level", "Low / Moderate / High")
    },
    "CatBoost": {
        1: ("Sensor Data", "Preprocessed Behaviors"),
        2: ("App Usage Data", "Categorical & Continuous"),
        3: ("Target Statistics", "Handling Categorical Data"),
        4: ("Continuous Binning", "Quantization into Buckets"),
        5: ("Ordered Boosting", "Prevent Target Leakage"),
        6: ("Oblivious Trees", "Prevent Overfitting"),
        7: ("Leaf Value Calc.", "Minimizing Expected Loss"),
        8: ("Sequential Ensemble", "Correct Previous Errors"),
        9: ("Aggregated Model", "Optimized Boundaries"),
        10: ("Stress Level", "Low / Moderate / High")
    },
    "XGBoost": {
        1: ("Sensor Data", "Preprocessed Behaviors"),
        2: ("App Usage Data", "Categorical & Continuous"),
        3: ("Sparsity-Aware", "Handling Missing Values"),
        4: ("Greedy Algorithm", "Optimal Feature Splitting"),
        5: ("2nd-Order Gradient", "Taylor Expansion of Loss"),
        6: ("Level-Wise Growth", "Depth-First Expansion"),
        7: ("L1 & L2 Reg.", "Control Model Complexity"),
        8: ("Tree Pruning", "Remove Negative Gain"),
        9: ("Boosted Trees", "Aggregated Weak Learners"),
        10: ("Stress Level", "Low / Moderate / High")
    },
    "ExtraTrees": {
        1: ("Sensor Data", "Preprocessed Behaviors"),
        2: ("App Usage Data", "Categorical & Continuous"),
        3: ("Bootstrap Sampling", "Random Subsets of Data"),
        4: ("Random Features", "Feature Subsets per Split"),
        5: ("Randomized Splits", "Extremely Randomized Cut"),
        6: ("Uncorrelated Trees", "Parallel Tree Generation"),
        7: ("Node Assignment", "Probability Calculation"),
        8: ("Tree Independence", "High Variance Reduction"),
        9: ("Majority Voting", "Aggregated Prediction"),
        10: ("Stress Level", "Low / Moderate / High")
    },
    "Stacking": {
        1: ("Sensor Data", "Preprocessed Behaviors"),
        2: ("App Usage Data", "Categorical & Continuous"),
        3: ("Tree Classifiers", "Extra Trees & RF"),
        4: ("Boost Classifiers", "LightGBM, XGB, CatBoost"),
        5: ("OOF Predictions", "K-Fold Cross Validation"),
        6: ("Meta-Features", "Aggregated Probabilities"),
        7: ("Meta-Learner", "Logistic Regression / MLP"),
        8: ("Boundary Opt.", "Resolve Inter-Class Conflicts"),
        9: ("Synchronized Model", "Strengths of Base Models"),
        10: ("Stress Level", "Low / Moderate / High")
    }
}

for model_name, texts in models.items():
    nodes_data = {}
    for i in range(1, 11):
        nodes_data[i] = {
            'x': coords[i][0],
            'y': coords[i][1],
            'title': texts[i][0],
            'subtitle': texts[i][1]
        }
    filename = f"PaperStyle_Architecture_{model_name}.png"
    generate_bw_architecture(model_name, nodes_data, filename)
    print(f"Generated {filename}")
