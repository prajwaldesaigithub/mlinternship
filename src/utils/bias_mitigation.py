"""
Bias Mitigation Module for ML Models
Implements various techniques to reduce bias in machine learning models.
"""

import pandas as pd
import numpy as np
from sklearn.utils.class_weight import compute_sample_weight
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split


def reweight_samples(y, protected_attribute, method='balanced'):
    """
    Reweight samples to balance representation across groups.
    
    Args:
        y: Target labels
        protected_attribute: Protected attribute values
        method: 'balanced' or 'custom'
    
    Returns:
        sample_weights: Array of sample weights
    """
    if method == 'balanced':
        # Balance classes within each protected group
        weights = np.ones(len(y))
        groups = protected_attribute.unique()
        
        for group in groups:
            group_mask = protected_attribute == group
            y_group = y[group_mask]
            
            # Calculate class weights for this group
            class_weights = compute_sample_weight('balanced', y_group)
            weights[group_mask] = class_weights
        
        # Normalize weights
        weights = weights / weights.mean()
        return weights
    
    elif method == 'custom':
        # Custom reweighting: balance both classes and groups
        weights = np.ones(len(y))
        groups = protected_attribute.unique()
        
        # Calculate group sizes
        group_sizes = {group: np.sum(protected_attribute == group) for group in groups}
        max_group_size = max(group_sizes.values())
        
        # Calculate class distribution
        class_counts = {0: np.sum(y == 0), 1: np.sum(y == 1)}
        total_samples = len(y)
        
        for idx in range(len(y)):
            if isinstance(protected_attribute, pd.Series):
                group = protected_attribute.iloc[idx]
            elif isinstance(protected_attribute, np.ndarray):
                group = protected_attribute[idx]
            else:
                group = protected_attribute[idx]
            
            if isinstance(y, pd.Series):
                label = y.iloc[idx]
            elif isinstance(y, np.ndarray):
                label = y[idx]
            else:
                label = y[idx]
            
            # Weight inversely proportional to group size
            group_weight = max_group_size / group_sizes[group]
            
            # Weight inversely proportional to class frequency
            class_weight = total_samples / (2 * class_counts[label])
            
            weights[idx] = group_weight * class_weight
        
        # Normalize
        weights = weights / weights.mean()
        return weights
    
    else:
        return np.ones(len(y))


def preprocess_balance_data(X, y, protected_attribute, method='undersample'):
    """
    Pre-process data to balance representation.
    
    Args:
        X: Features
        y: Target labels
        protected_attribute: Protected attribute
        method: 'undersample', 'oversample', or 'smote'
    
    Returns:
        X_balanced, y_balanced, protected_balanced
    """
    df = pd.DataFrame(X) if not isinstance(X, pd.DataFrame) else X.copy()
    df['target'] = y
    df['protected'] = protected_attribute
    
    if method == 'undersample':
        # Undersample majority groups
        groups = protected_attribute.unique()
        min_group_size = min([np.sum(protected_attribute == g) for g in groups])
        
        balanced_dfs = []
        for group in groups:
            group_df = df[df['protected'] == group]
            if len(group_df) > min_group_size:
                group_df = group_df.sample(n=min_group_size, random_state=42)
            balanced_dfs.append(group_df)
        
        balanced_df = pd.concat(balanced_dfs, ignore_index=True)
        balanced_df = balanced_df.sample(frac=1, random_state=42).reset_index(drop=True)
        
        X_balanced = balanced_df.drop(columns=['target', 'protected'])
        y_balanced = balanced_df['target']
        protected_balanced = balanced_df['protected']
        
        return X_balanced, y_balanced, protected_balanced
    
    elif method == 'oversample':
        # Oversample minority groups
        groups = protected_attribute.unique()
        max_group_size = max([np.sum(protected_attribute == g) for g in groups])
        
        balanced_dfs = []
        for group in groups:
            group_df = df[df['protected'] == group]
            if len(group_df) < max_group_size:
                # Oversample
                n_samples = max_group_size - len(group_df)
                oversampled = group_df.sample(n=n_samples, replace=True, random_state=42)
                group_df = pd.concat([group_df, oversampled], ignore_index=True)
            balanced_dfs.append(group_df)
        
        balanced_df = pd.concat(balanced_dfs, ignore_index=True)
        balanced_df = balanced_df.sample(frac=1, random_state=42).reset_index(drop=True)
        
        X_balanced = balanced_df.drop(columns=['target', 'protected'])
        y_balanced = balanced_df['target']
        protected_balanced = balanced_df['protected']
        
        return X_balanced, y_balanced, protected_balanced
    
    else:
        return X, y, protected_attribute


def post_process_predictions(y_pred, y_pred_proba, protected_attribute, threshold_adjustment=True):
    """
    Post-process predictions to achieve fairness.
    
    Args:
        y_pred: Predicted labels
        y_pred_proba: Prediction probabilities
        protected_attribute: Protected attribute
        threshold_adjustment: Whether to adjust thresholds per group
    
    Returns:
        y_pred_adjusted: Adjusted predictions
    """
    if not threshold_adjustment:
        return y_pred
    
    # Adjust thresholds per group to achieve demographic parity
    groups = protected_attribute.unique()
    group_thresholds = {}
    
    # Calculate current positive rates
    for group in groups:
        group_mask = protected_attribute == group
        current_rate = np.mean(y_pred[group_mask] == 1)
        group_thresholds[group] = current_rate
    
    # Find target rate (average or minimum)
    target_rate = min(group_thresholds.values())  # Use minimum for fairness
    
    # Adjust thresholds
    y_pred_adjusted = y_pred.copy()
    
    for group in groups:
        group_mask = protected_attribute == group
        group_proba = y_pred_proba[group_mask] if y_pred_proba is not None else None
        
        if group_proba is not None:
            # Find threshold that achieves target rate
            sorted_proba = np.sort(group_proba)[::-1]
            n_positive = int(target_rate * len(group_proba))
            if n_positive > 0 and n_positive < len(sorted_proba):
                threshold = sorted_proba[n_positive - 1]
                y_pred_adjusted[group_mask] = (group_proba >= threshold).astype(int)
    
    return y_pred_adjusted


def apply_mitigation_strategy(X_train, y_train, protected_train, strategy='reweighting', **kwargs):
    """
    Apply bias mitigation strategy.
    
    Args:
        X_train: Training features
        y_train: Training labels
        protected_train: Protected attribute for training
        strategy: 'reweighting', 'preprocessing', or 'none'
        **kwargs: Additional arguments for specific strategies
    
    Returns:
        Processed data or weights
    """
    if strategy == 'reweighting':
        method = kwargs.get('reweight_method', 'balanced')
        weights = reweight_samples(y_train, protected_train, method=method)
        return {'weights': weights, 'X': X_train, 'y': y_train, 'protected': protected_train}
    
    elif strategy == 'preprocessing':
        method = kwargs.get('preprocess_method', 'undersample')
        X_balanced, y_balanced, protected_balanced = preprocess_balance_data(
            X_train, y_train, protected_train, method=method
        )
        return {'weights': None, 'X': X_balanced, 'y': y_balanced, 'protected': protected_balanced}
    
    else:
        return {'weights': None, 'X': X_train, 'y': y_train, 'protected': protected_train}
