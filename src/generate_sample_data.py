"""
Generate sample dataset for testing the ML pipeline.
"""

import pandas as pd
import numpy as np
from pathlib import Path


def generate_sample_data(n_samples=1000, output_path="data/raw/dataset.csv"):
    """Generate a sample classification dataset."""
    np.random.seed(42)
    
    # Generate features
    n_features = 10
    X = np.random.randn(n_samples, n_features)
    
    # Create feature names
    feature_names = [f"feature_{i+1}" for i in range(n_features)]
    
    # Create some correlation with target
    # Target is binary classification based on feature combinations
    y = (
        (X[:, 0] > 0.5).astype(int)
        + (X[:, 1] < -0.3).astype(int)
        + (X[:, 2] * X[:, 3] > 0.2).astype(int)
    )
    y = (y >= 2).astype(int)  # Binary classification
    
    # Add some noise
    noise = np.random.binomial(1, 0.1, n_samples)
    y = (y + noise) % 2
    
    # Create DataFrame
    data = pd.DataFrame(X, columns=feature_names)
    data["target"] = y
    
    # Add some missing values (optional)
    missing_indices = np.random.choice(n_samples, size=int(n_samples * 0.05), replace=False)
    missing_features = np.random.choice(n_features, size=len(missing_indices))
    for idx, feat_idx in zip(missing_indices, missing_features):
        data.iloc[idx, feat_idx] = np.nan
    
    # Add some categorical features
    data["category"] = np.random.choice(["A", "B", "C"], size=n_samples)
    
    # Save to CSV
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(output_path, index=False)
    
    print(f"Sample dataset generated: {data.shape[0]} samples, {data.shape[1]} features")
    print(f"Saved to: {output_path}")
    print(f"\nTarget distribution:")
    print(data["target"].value_counts())
    
    return data


if __name__ == "__main__":
    generate_sample_data()
