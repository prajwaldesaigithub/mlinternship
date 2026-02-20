"""
Main training script for the ML pipeline.
"""

import argparse
import yaml
import pandas as pd
import numpy as np
from pathlib import Path
import pickle
import json
from datetime import datetime

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
    f1_score,
    precision_score,
    recall_score,
)

import matplotlib.pyplot as plt
import seaborn as sns

# Import bias analysis module
from utils.bias_analysis import (
    analyze_bias,
    visualize_bias,
    generate_bias_report,
)

# Import bias mitigation module
from utils.bias_mitigation import (
    apply_mitigation_strategy,
    post_process_predictions,
)

# Set style for plots
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)


def load_config(config_path):
    """Load configuration from YAML file."""
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    return config


def load_data(data_path):
    """Load dataset from CSV file."""
    df = pd.read_csv(data_path)
    print(f"Dataset loaded: {df.shape[0]} samples, {df.shape[1]} features")
    return df


def preprocess_data(df, config):
    """Preprocess the dataset."""
    print("\n=== Preprocessing Data ===")
    
    # Handle missing values
    if config["preprocessing"]["handle_missing_values"]:
        print("Handling missing values...")
        df = df.dropna()
        print(f"After dropping missing values: {df.shape[0]} samples")
    
    # Separate features and target
    target_col = config["data"]["target_column"]
    if target_col not in df.columns:
        raise ValueError(f"Target column '{target_col}' not found in dataset")
    
    # Check for protected attribute (for bias analysis)
    protected_attr = None
    if config.get("bias_analysis", {}).get("enabled", False):
        protected_col = config["bias_analysis"].get("protected_attribute", None)
        if protected_col and protected_col in df.columns:
            protected_attr = df[protected_col].copy()
            print(f"Protected attribute '{protected_col}' found for bias analysis")
        else:
            print("Warning: Bias analysis enabled but protected attribute not found or not specified")
    
    X = df.drop(columns=[target_col])
    if protected_attr is not None:
        # Remove protected attribute from features (don't use it for prediction)
        protected_col = config["bias_analysis"].get("protected_attribute")
        if protected_col in X.columns:
            X = X.drop(columns=[protected_col])
    
    y = df[target_col]

    # Normalize common binary label conventions to 0/1
    # Example: ILPD dataset uses 1 = patient, 2 = not patient
    unique_labels = sorted(pd.Series(y).dropna().unique().tolist())
    if unique_labels == [1, 2]:
        y = pd.Series(y).map({1: 1, 2: 0}).astype(int)
        print("Normalized target labels from {1,2} to {1,0}")
    else:
        # Ensure integer labels when possible
        try:
            y = pd.Series(y).astype(int)
        except Exception:
            y = pd.Series(y)
    
    # Encode categorical variables
    encoding_method = config["preprocessing"]["encoding_method"]
    if encoding_method == "one-hot":
        X = pd.get_dummies(X, drop_first=True)
        print(f"One-hot encoding applied. Features: {X.shape[1]}")
    
    # Split data
    test_size = config["data"]["test_size"]
    random_state = config["data"]["random_state"]
    
    # Split protected attribute if available (use same split indices)
    protected_train = None
    protected_test = None
    if protected_attr is not None:
        # Use the same indices for splitting
        X_train, X_test, y_train, y_test, protected_train, protected_test = train_test_split(
            X, y, protected_attr, test_size=test_size, random_state=random_state, stratify=y
        )
    else:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state, stratify=y
        )
    
    # Scale features
    scaling_method = config["preprocessing"]["scaling_method"]
    scaler = None
    if scaling_method == "standard":
        scaler = StandardScaler()
    elif scaling_method == "minmax":
        scaler = MinMaxScaler()
    elif scaling_method == "robust":
        scaler = RobustScaler()
    
    if scaler:
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)
        print(f"Applied {scaling_method} scaling")
    
    return X_train, X_test, y_train, y_test, scaler, protected_train, protected_test


def get_model(model_name, hyperparameters):
    """Get model instance based on configuration."""
    if model_name == "random_forest":
        params = hyperparameters.get("random_forest", {})
        return RandomForestClassifier(**params, random_state=42)
    elif model_name == "logistic_regression":
        params = hyperparameters.get("logistic_regression", {})
        return LogisticRegression(**params, random_state=42)
    elif model_name == "svm":
        params = hyperparameters.get("svm", {})
        return SVC(**params, probability=True, random_state=42)
    else:
        raise ValueError(f"Unknown model: {model_name}")


def train_model(X_train, y_train, config, protected_train=None, sample_weights=None):
    """Train the model."""
    print("\n=== Training Model ===")
    
    model_name = config["model"]["name"]
    hyperparameters = config["model"]["hyperparameters"]
    
    model = get_model(model_name, hyperparameters)
    print(f"Training {model_name}...")
    
    # Apply bias mitigation if enabled
    if config.get("bias_mitigation", {}).get("enabled", False) and protected_train is not None:
        strategy = config["bias_mitigation"].get("strategy", "reweighting")
        print(f"Applying bias mitigation strategy: {strategy}")
        
        mitigation_result = apply_mitigation_strategy(
            X_train, y_train, protected_train,
            strategy=strategy,
            reweight_method=config["bias_mitigation"].get("reweight_method", "balanced"),
            preprocess_method=config["bias_mitigation"].get("preprocess_method", "undersample")
        )
        
        X_train = mitigation_result["X"]
        y_train = mitigation_result["y"]
        protected_train = mitigation_result["protected"]
        sample_weights = mitigation_result.get("weights")
        
        if sample_weights is not None:
            print(f"Using sample weights for bias mitigation")
    
    # Cross-validation
    if config["training"]["cross_validation"]:
        cv_folds = config["training"]["cv_folds"]
        scoring = config["training"]["scoring_metric"]
        if sample_weights is not None:
            cv_scores = cross_val_score(model, X_train, y_train, cv=cv_folds, scoring=scoring, 
                                       fit_params={'sample_weight': sample_weights})
        else:
            cv_scores = cross_val_score(model, X_train, y_train, cv=cv_folds, scoring=scoring)
        print(f"Cross-validation {scoring} scores: {cv_scores}")
        print(f"Mean CV {scoring}: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    
    # Train on full training set
    if sample_weights is not None:
        model.fit(X_train, y_train, sample_weight=sample_weights)
    else:
        model.fit(X_train, y_train)
    print("Model training completed!")
    
    return model


def evaluate_model(model, X_test, y_test, config, protected_test=None):
    """Evaluate the model and generate reports."""
    print("\n=== Evaluating Model ===")
    
    # Predictions
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba") else None
    
    # Calculate metrics
    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "f1_score": f1_score(y_test, y_pred, average="weighted"),
        "precision": precision_score(y_test, y_pred, average="weighted"),
        "recall": recall_score(y_test, y_pred, average="weighted"),
    }
    
    if y_pred_proba is not None:
        try:
            metrics["roc_auc"] = roc_auc_score(y_test, y_pred_proba)
        except:
            pass
    
    # Print metrics
    print("\nModel Performance Metrics:")
    for metric, value in metrics.items():
        print(f"  {metric}: {value:.4f}")
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    print("\nConfusion Matrix:")
    print(cm)
    
    # Post-processing mitigation if enabled
    if config.get("bias_mitigation", {}).get("enabled", False) and \
       config["bias_mitigation"].get("post_processing", False) and \
       protected_test is not None and y_pred_proba is not None:
        print("\n=== Applying Post-Processing Mitigation ===")
        y_pred = post_process_predictions(y_pred, y_pred_proba, protected_test, threshold_adjustment=True)
        print("Post-processing applied to predictions")
    
    # Bias Analysis
    bias_results = None
    if config.get("bias_analysis", {}).get("enabled", False) and protected_test is not None:
        print("\n=== Bias Analysis ===")
        bias_results = analyze_bias(y_test, y_pred, protected_test, config)
        
        # Print key bias metrics
        if "demographic_parity_difference" in bias_results:
            dp_diff = bias_results["demographic_parity_difference"]
            print(f"\nDemographic Parity Difference: {dp_diff:.4f}")
            if dp_diff < 0.1:
                print("  Status: FAIR")
            elif dp_diff < 0.2:
                print("  Status: MODERATE BIAS")
            else:
                print("  Status: HIGH BIAS")
        
        if "equalized_odds_tpr" in bias_results:
            tpr_diff = bias_results["equalized_odds_tpr"]
            fpr_diff = bias_results.get("equalized_odds_fpr", 0)
            print(f"\nEqualized Odds - TPR Difference: {tpr_diff:.4f}")
            print(f"Equalized Odds - FPR Difference: {fpr_diff:.4f}")
        
        # Generate bias visualizations
        if config["bias_analysis"].get("save_plots", True):
            plots_path = Path(config["evaluation"]["plots_path"])
            visualize_bias(
                y_test, y_pred, protected_test,
                save_path=plots_path / "bias_analysis.png"
            )
        
        # Generate bias report
        if config["bias_analysis"].get("generate_report", True):
            report_path = Path(config["evaluation"]["report_path"]).parent / "bias_analysis_report.txt"
            generate_bias_report(bias_results, save_path=report_path)
    
    # Generate plots
    if config["evaluation"]["save_plots"]:
        save_plots(y_test, y_pred, y_pred_proba, cm, config)
    
    # Save evaluation report
    if config["evaluation"]["generate_report"]:
        save_report(metrics, classification_report(y_test, y_pred), cm, config, bias_results)
    
    return metrics, bias_results


def save_plots(y_test, y_pred, y_pred_proba, cm, config):
    """Save evaluation plots."""
    plots_path = Path(config["evaluation"]["plots_path"])
    plots_path.mkdir(parents=True, exist_ok=True)
    
    # Confusion Matrix Plot
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", cbar=False)
    plt.title("Confusion Matrix")
    plt.ylabel("True Label")
    plt.xlabel("Predicted Label")
    plt.tight_layout()
    plt.savefig(plots_path / "confusion_matrix.png", dpi=300, bbox_inches="tight")
    plt.close()
    
    # ROC Curve (if probabilities available)
    if y_pred_proba is not None:
        from sklearn.metrics import roc_curve
        
        fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
        plt.figure(figsize=(8, 6))
        plt.plot(fpr, tpr, linewidth=2, label="ROC Curve")
        plt.plot([0, 1], [0, 1], "k--", label="Random")
        plt.xlabel("False Positive Rate")
        plt.ylabel("True Positive Rate")
        plt.title("ROC Curve")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(plots_path / "roc_curve.png", dpi=300, bbox_inches="tight")
        plt.close()
    
    print(f"\nPlots saved to {plots_path}")


def save_report(metrics, classification_report, cm, config, bias_results=None):
    """Save evaluation report to file."""
    report_path = Path(config["evaluation"]["report_path"])
    report_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(report_path, "w") as f:
        f.write("=" * 50 + "\n")
        f.write("MODEL EVALUATION REPORT\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("PERFORMANCE METRICS\n")
        f.write("-" * 50 + "\n")
        for metric, value in metrics.items():
            f.write(f"{metric.upper()}: {value:.4f}\n")
        
        f.write("\nCLASSIFICATION REPORT\n")
        f.write("-" * 50 + "\n")
        f.write(classification_report)
        
        f.write("\nCONFUSION MATRIX\n")
        f.write("-" * 50 + "\n")
        f.write(str(cm))
        
        if bias_results:
            f.write("\n\nBIAS ANALYSIS\n")
            f.write("-" * 50 + "\n")
            f.write("See bias_analysis_report.txt for detailed bias analysis.\n")
    
    print(f"\nEvaluation report saved to {report_path}")


def save_model(model, scaler, config):
    """Save the trained model and scaler."""
    model_path = Path(config["evaluation"]["model_path"])
    model_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Save model
    with open(model_path, "wb") as f:
        pickle.dump(model, f)
    
    # Save scaler if exists
    if scaler:
        scaler_path = model_path.parent / "scaler.pkl"
        with open(scaler_path, "wb") as f:
            pickle.dump(scaler, f)
    
    print(f"\nModel saved to {model_path}")


def main():
    parser = argparse.ArgumentParser(description="Train ML model")
    parser.add_argument(
        "--config",
        type=str,
        default="configs/config.yaml",
        help="Path to configuration file",
    )
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    
    # Load data
    data_path = config["data"]["raw_data_path"]
    df = load_data(data_path)
    
    # Preprocess data
    X_train, X_test, y_train, y_test, scaler, protected_train, protected_test = preprocess_data(df, config)
    
    # Train model
    model = train_model(X_train, y_train, config, protected_train)
    
    # Evaluate model
    metrics, bias_results = evaluate_model(model, X_test, y_test, config, protected_test)
    
    # Save model
    if config["evaluation"]["save_model"]:
        save_model(model, scaler, config)
    
    print("\n" + "=" * 50)
    print("Training pipeline completed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    main()
