"""
Bias Analysis Module for ML Models
Analyzes fairness and bias across protected attributes.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)


def calculate_demographic_parity(y_pred, protected_attribute):
    """
    Calculate Demographic Parity (Statistical Parity).
    
    Measures if positive predictions are distributed equally across groups.
    Returns the difference in positive prediction rates.
    
    Returns:
        dict: Demographic parity metrics
    """
    results = {}
    
    # Get unique groups
    groups = protected_attribute.unique()
    
    # Calculate positive prediction rate for each group
    group_rates = {}
    for group in groups:
        group_mask = protected_attribute == group
        group_predictions = y_pred[group_mask]
        positive_rate = np.mean(group_predictions == 1)
        group_rates[group] = positive_rate
        results[f"positive_rate_{group}"] = positive_rate
    
    # Calculate difference (max - min)
    if len(group_rates) > 1:
        rates = list(group_rates.values())
        results["demographic_parity_difference"] = max(rates) - min(rates)
        results["demographic_parity_ratio"] = min(rates) / max(rates) if max(rates) > 0 else 0
    else:
        results["demographic_parity_difference"] = 0
        results["demographic_parity_ratio"] = 1
    
    return results


def calculate_equalized_odds(y_true, y_pred, protected_attribute):
    """
    Calculate Equalized Odds (Equal Opportunity).
    
    Measures if true positive rate and false positive rate are equal across groups.
    
    Returns:
        dict: Equalized odds metrics
    """
    results = {}
    groups = protected_attribute.unique()
    
    group_metrics = {}
    for group in groups:
        group_mask = protected_attribute == group
        y_true_group = y_true[group_mask]
        y_pred_group = y_pred[group_mask]
        
        # Calculate confusion matrix
        cm = confusion_matrix(y_true_group, y_pred_group)
        if cm.shape == (2, 2):
            tn, fp, fn, tp = cm.ravel()
            tpr = tp / (tp + fn) if (tp + fn) > 0 else 0  # True Positive Rate
            fpr = fp / (fp + tn) if (fp + tn) > 0 else 0  # False Positive Rate
        else:
            tpr = 0
            fpr = 0
        
        group_metrics[group] = {"tpr": tpr, "fpr": fpr}
        results[f"tpr_{group}"] = tpr
        results[f"fpr_{group}"] = fpr
    
    # Calculate differences
    if len(group_metrics) > 1:
        tprs = [m["tpr"] for m in group_metrics.values()]
        fprs = [m["fpr"] for m in group_metrics.values()]
        
        results["tpr_difference"] = max(tprs) - min(tprs)
        results["fpr_difference"] = max(fprs) - min(fprs)
        results["equalized_odds_tpr"] = results["tpr_difference"]
        results["equalized_odds_fpr"] = results["fpr_difference"]
    else:
        results["tpr_difference"] = 0
        results["fpr_difference"] = 0
        results["equalized_odds_tpr"] = 0
        results["equalized_odds_fpr"] = 0
    
    return results


def calculate_group_performance(y_true, y_pred, protected_attribute):
    """
    Calculate performance metrics for each group.
    
    Returns:
        dict: Performance metrics per group
    """
    results = {}
    groups = protected_attribute.unique()
    
    for group in groups:
        group_mask = protected_attribute == group
        y_true_group = y_true[group_mask]
        y_pred_group = y_pred[group_mask]
        
        if len(y_true_group) > 0:
            results[f"accuracy_{group}"] = accuracy_score(y_true_group, y_pred_group)
            results[f"precision_{group}"] = precision_score(y_true_group, y_pred_group, zero_division=0)
            results[f"recall_{group}"] = recall_score(y_true_group, y_pred_group, zero_division=0)
            results[f"f1_{group}"] = f1_score(y_true_group, y_pred_group, zero_division=0)
            results[f"count_{group}"] = len(y_true_group)
        else:
            results[f"accuracy_{group}"] = 0
            results[f"precision_{group}"] = 0
            results[f"recall_{group}"] = 0
            results[f"f1_{group}"] = 0
            results[f"count_{group}"] = 0
    
    return results


def analyze_bias(y_true, y_pred, protected_attribute, config=None):
    """
    Comprehensive bias analysis.
    
    Args:
        y_true: True labels
        y_pred: Predicted labels
        protected_attribute: Protected attribute (e.g., gender, race)
        config: Configuration dictionary (optional)
    
    Returns:
        dict: Complete bias analysis results
    """
    results = {}
    
    # Demographic Parity
    demo_parity = calculate_demographic_parity(y_pred, protected_attribute)
    results.update(demo_parity)
    
    # Equalized Odds
    equal_odds = calculate_equalized_odds(y_true, y_pred, protected_attribute)
    results.update(equal_odds)
    
    # Group Performance
    group_perf = calculate_group_performance(y_true, y_pred, protected_attribute)
    results.update(group_perf)
    
    return results


def visualize_bias(y_true, y_pred, protected_attribute, save_path=None):
    """
    Create visualizations for bias analysis.
    
    Args:
        y_true: True labels
        y_pred: Predicted labels
        protected_attribute: Protected attribute
        save_path: Path to save plots
    """
    groups = protected_attribute.unique()
    n_groups = len(groups)
    
    if n_groups == 0:
        return
    
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Bias Analysis Report", fontsize=16, fontweight="bold")
    
    # 1. Positive Prediction Rate by Group
    ax1 = axes[0, 0]
    positive_rates = []
    group_labels = []
    for group in groups:
        group_mask = protected_attribute == group
        group_predictions = y_pred[group_mask]
        positive_rate = np.mean(group_predictions == 1)
        positive_rates.append(positive_rate)
        group_labels.append(str(group))
    
    ax1.bar(group_labels, positive_rates, color=["#3498db", "#e74c3c", "#2ecc71", "#f39c12"][:n_groups])
    ax1.set_title("Positive Prediction Rate by Group\n(Demographic Parity)")
    ax1.set_ylabel("Positive Prediction Rate")
    ax1.set_xlabel("Group")
    ax1.set_ylim([0, 1])
    ax1.grid(True, alpha=0.3)
    for i, v in enumerate(positive_rates):
        ax1.text(i, v + 0.02, f"{v:.3f}", ha="center", va="bottom")
    
    # 2. Accuracy by Group
    ax2 = axes[0, 1]
    accuracies = []
    for group in groups:
        group_mask = protected_attribute == group
        y_true_group = y_true[group_mask]
        y_pred_group = y_pred[group_mask]
        acc = accuracy_score(y_true_group, y_pred_group)
        accuracies.append(acc)
    
    ax2.bar(group_labels, accuracies, color=["#3498db", "#e74c3c", "#2ecc71", "#f39c12"][:n_groups])
    ax2.set_title("Accuracy by Group")
    ax2.set_ylabel("Accuracy")
    ax2.set_xlabel("Group")
    ax2.set_ylim([0, 1])
    ax2.grid(True, alpha=0.3)
    for i, v in enumerate(accuracies):
        ax2.text(i, v + 0.02, f"{v:.3f}", ha="center", va="bottom")
    
    # 3. True Positive Rate and False Positive Rate by Group
    ax3 = axes[1, 0]
    tprs = []
    fprs = []
    for group in groups:
        group_mask = protected_attribute == group
        y_true_group = y_true[group_mask]
        y_pred_group = y_pred[group_mask]
        cm = confusion_matrix(y_true_group, y_pred_group)
        if cm.shape == (2, 2):
            tn, fp, fn, tp = cm.ravel()
            tpr = tp / (tp + fn) if (tp + fn) > 0 else 0
            fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
        else:
            tpr = 0
            fpr = 0
        tprs.append(tpr)
        fprs.append(fpr)
    
    x = np.arange(len(group_labels))
    width = 0.35
    ax3.bar(x - width/2, tprs, width, label="True Positive Rate", color="#2ecc71")
    ax3.bar(x + width/2, fprs, width, label="False Positive Rate", color="#e74c3c")
    ax3.set_title("TPR and FPR by Group\n(Equalized Odds)")
    ax3.set_ylabel("Rate")
    ax3.set_xlabel("Group")
    ax3.set_xticks(x)
    ax3.set_xticklabels(group_labels)
    ax3.set_ylim([0, 1])
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # 4. Confusion Matrix by Group
    ax4 = axes[1, 1]
    if n_groups <= 2:
        # Show confusion matrices side by side
        for idx, group in enumerate(groups):
            group_mask = protected_attribute == group
            y_true_group = y_true[group_mask]
            y_pred_group = y_pred[group_mask]
            cm = confusion_matrix(y_true_group, y_pred_group)
            
            # Create subplot for each group
            if idx == 0:
                im = ax4.imshow(cm, cmap="Blues", aspect="auto")
                ax4.set_title(f"Confusion Matrix - Group {group}")
                ax4.set_ylabel("True Label")
                ax4.set_xlabel("Predicted Label")
                plt.colorbar(im, ax=ax4)
                # Add text annotations
                for i in range(cm.shape[0]):
                    for j in range(cm.shape[1]):
                        ax4.text(j, i, str(cm[i, j]), ha="center", va="center", color="black")
    else:
        ax4.text(0.5, 0.5, f"{n_groups} groups detected.\nSee detailed report.", 
                ha="center", va="center", transform=ax4.transAxes, fontsize=12)
        ax4.set_title("Confusion Matrix")
    
    plt.tight_layout()
    
    if save_path:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches="tight")
        print(f"Bias analysis plots saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def generate_bias_report(bias_results, save_path=None):
    """
    Generate a text report of bias analysis.
    
    Args:
        bias_results: Dictionary of bias metrics
        save_path: Path to save report
    """
    report_lines = []
    report_lines.append("=" * 60)
    report_lines.append("BIAS ANALYSIS REPORT")
    report_lines.append("=" * 60)
    report_lines.append("")
    
    # Demographic Parity
    report_lines.append("DEMOGRAPHIC PARITY (Statistical Parity)")
    report_lines.append("-" * 60)
    if "demographic_parity_difference" in bias_results:
        dp_diff = bias_results["demographic_parity_difference"]
        dp_ratio = bias_results.get("demographic_parity_ratio", 0)
        report_lines.append(f"Difference in Positive Prediction Rates: {dp_diff:.4f}")
        report_lines.append(f"Ratio (min/max): {dp_ratio:.4f}")
        if dp_diff < 0.1:
            report_lines.append("Status: FAIR (difference < 0.1)")
        elif dp_diff < 0.2:
            report_lines.append("Status: MODERATE BIAS (difference 0.1-0.2)")
        else:
            report_lines.append("Status: HIGH BIAS (difference > 0.2)")
    report_lines.append("")
    
    # Equalized Odds
    report_lines.append("EQUALIZED ODDS (Equal Opportunity)")
    report_lines.append("-" * 60)
    if "equalized_odds_tpr" in bias_results:
        tpr_diff = bias_results["equalized_odds_tpr"]
        fpr_diff = bias_results.get("equalized_odds_fpr", 0)
        report_lines.append(f"True Positive Rate Difference: {tpr_diff:.4f}")
        report_lines.append(f"False Positive Rate Difference: {fpr_diff:.4f}")
        if tpr_diff < 0.1 and fpr_diff < 0.1:
            report_lines.append("Status: FAIR (both differences < 0.1)")
        else:
            report_lines.append("Status: BIAS DETECTED")
    report_lines.append("")
    
    # Group Performance
    report_lines.append("GROUP PERFORMANCE METRICS")
    report_lines.append("-" * 60)
    group_keys = [k for k in bias_results.keys() if k.startswith("accuracy_")]
    for key in group_keys:
        group = key.replace("accuracy_", "")
        acc = bias_results.get(f"accuracy_{group}", 0)
        prec = bias_results.get(f"precision_{group}", 0)
        rec = bias_results.get(f"recall_{group}", 0)
        f1 = bias_results.get(f"f1_{group}", 0)
        count = bias_results.get(f"count_{group}", 0)
        
        report_lines.append(f"\nGroup: {group} (n={count})")
        report_lines.append(f"  Accuracy:  {acc:.4f}")
        report_lines.append(f"  Precision: {prec:.4f}")
        report_lines.append(f"  Recall:    {rec:.4f}")
        report_lines.append(f"  F1-Score:  {f1:.4f}")
    
    report_lines.append("")
    report_lines.append("=" * 60)
    
    report_text = "\n".join(report_lines)
    
    if save_path:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        with open(save_path, "w") as f:
            f.write(report_text)
        print(f"Bias analysis report saved to {save_path}")
    
    return report_text
