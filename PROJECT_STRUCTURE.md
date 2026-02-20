# Project Structure

## Overview

This is a professional machine learning project structure designed for internship submissions. It follows best practices for ML project organization and includes all necessary components for a complete ML pipeline.

## Directory Structure

```
mlinternship/
│
├── configs/                    # Configuration files
│   └── config.yaml            # Main configuration file for ML pipeline
│
├── data/                       # Data directory
│   ├── raw/                   # Raw, unprocessed datasets
│   └── processed/             # Cleaned and processed datasets
│
├── models/                     # Trained model files (.pkl, .joblib, etc.)
│
├── notebooks/                  # Jupyter notebooks for exploration
│   └── 01_data_exploration.ipynb
│
├── results/                    # Results, plots, and evaluation reports
│
├── src/                        # Source code
│   ├── train.py               # Main training script
│   ├── generate_sample_data.py # Sample data generator
│   └── utils/                 # Utility functions
│       └── data_loader.py     # Data loading utilities
│
├── .gitignore                  # Git ignore file
├── README.md                   # Project documentation
├── QUICK_REFERENCE.md         # Quick command reference
└── requirements.txt           # Python dependencies
```

## Key Features

### 1. **Modular Code Structure**
   - Separated concerns (data loading, preprocessing, training, evaluation)
   - Reusable utility functions
   - Configuration-driven approach

### 2. **Complete ML Pipeline**
   - Data loading and preprocessing
   - Multiple model support (Random Forest, Logistic Regression, SVM)
   - Cross-validation
   - Comprehensive evaluation metrics
   - Visualization and reporting

### 3. **Professional Standards**
   - Proper project organization
   - Documentation (README, QUICK_REFERENCE)
   - Version control ready (.gitignore)
   - Reproducible experiments (configuration files)

### 4. **Flexibility**
   - Easy to add new models
   - Configurable preprocessing steps
   - Extensible evaluation metrics
   - Support for custom datasets

## Files Description

### Core Files

- **`src/train.py`**: Main training script that orchestrates the entire ML pipeline
- **`configs/config.yaml`**: Centralized configuration for all pipeline parameters
- **`requirements.txt`**: All Python dependencies with versions

### Utility Files

- **`src/utils/data_loader.py`**: Helper functions for data loading and quality checks
- **`src/generate_sample_data.py`**: Script to generate sample data for testing

### Documentation

- **`README.md`**: Main project documentation
- **`QUICK_REFERENCE.md`**: Quick command reference card
- **`PROJECT_STRUCTURE.md`**: This file - explains the project structure

### Notebooks

- **`notebooks/01_data_exploration.ipynb`**: Template notebook for data exploration

## Usage Workflow

1. **Setup**: Install dependencies from `requirements.txt`
2. **Data**: Place your dataset in `data/raw/` or generate sample data
3. **Configure**: Update `configs/config.yaml` with your settings
4. **Train**: Run `python src/train.py --config configs/config.yaml`
5. **Analyze**: Check results in `results/` directory
6. **Explore**: Use notebooks for detailed analysis

## Customization

### Adding a New Model

1. Add model class to `get_model()` function in `src/train.py`
2. Add hyperparameters to `configs/config.yaml`
3. Update model name in config

### Adding New Preprocessing Steps

1. Modify `preprocess_data()` function in `src/train.py`
2. Add configuration options in `configs/config.yaml`

### Adding New Metrics

1. Import metric from sklearn.metrics
2. Add calculation in `evaluate_model()` function
3. Update report generation

## Best Practices Followed

✅ Separation of concerns  
✅ Configuration management  
✅ Reproducibility  
✅ Documentation  
✅ Version control ready  
✅ Modular and extensible code  
✅ Professional project structure  
