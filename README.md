# Machine Learning Internship Project

A comprehensive machine learning project demonstrating end-to-end ML pipeline implementation.

## Project Structure

```
mlinternship/
├── data/
│   ├── raw/              # Raw datasets
│   └── processed/        # Processed/cleaned datasets
├── models/               # Trained model files
├── notebooks/            # Jupyter notebooks for exploration
├── src/
│   └── utils/           # Utility functions
├── configs/             # Configuration files
├── results/             # Results, plots, and reports
├── requirements.txt     # Python dependencies
└── README.md           # Project documentation
```

## Setup

1. **Clone the repository** (if applicable)
   ```bash
   git clone <repository-url>
   cd mlinternship
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Quick Start

### Option 1: Automated Setup (Windows)
```bash
setup.bat
```

### Option 2: Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the ML Pipeline

**With sample data:**
```bash
python src/generate_sample_data.py
python src/train.py --config configs/config.yaml
```

**Quick demo:**
```bash
python demo.py
```

### Using Your Own Dataset

1. Place your CSV file in `data/raw/`
2. Update `configs/config.yaml`:
   - Set `raw_data_path` to your file
   - Set `target_column` to your target column name
3. Run: `python src/train.py --config configs/config.yaml`

📖 **See `USING_REAL_DATASET.md` for detailed instructions**

### Running Jupyter Notebooks

```bash
jupyter notebook notebooks/
```

## Project Features

- **Data Preprocessing**: Comprehensive data cleaning and feature engineering
- **Model Training**: Multiple ML algorithms with hyperparameter tuning
- **Model Evaluation**: Detailed metrics and visualization
- **Bias Analysis**: Fairness metrics (SPD, EOD, DIR) and bias detection across protected attributes
- **Bias Mitigation**: Reweighting, pre-processing, and post-processing techniques
- **Reproducibility**: Configuration-based approach for easy experimentation

## Documentation

- 📖 **[HOW_TO_RUN.md](HOW_TO_RUN.md)** - Step-by-step running instructions
- ⚡ **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Quick command reference card
- 📊 **[USING_REAL_DATASET.md](USING_REAL_DATASET.md)** - Guide for using your own datasets
- 🔍 **[BIAS_ANALYSIS_GUIDE.md](BIAS_ANALYSIS_GUIDE.md)** - Complete bias analysis guide
- 🎯 **[HOW_TO_APPLY_BIAS_ANALYSIS.md](HOW_TO_APPLY_BIAS_ANALYSIS.md)** - Quick guide for applying bias analysis
- 🎯 **[SHOWCASE_GUIDE.md](SHOWCASE_GUIDE.md)** - How to showcase/demo the project
- ❓ **[FAQ.md](FAQ.md)** - Frequently asked questions
- 📁 **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Project organization details

## Models Implemented

- **Random Forest** - Robust, handles non-linear relationships
- **Logistic Regression** - Fast, interpretable
- **Support Vector Machine (SVM)** - Good for complex patterns

## Key Features

- ✅ **Modular Design** - Clean separation of concerns
- ✅ **Configuration-Driven** - Easy to experiment without code changes
- ✅ **Comprehensive Evaluation** - Multiple metrics and visualizations
- ✅ **Bias Analysis** - Fairness metrics (SPD, EOD, DIR) with comprehensive reporting
- ✅ **Bias Mitigation** - Reweighting, pre-processing, and post-processing techniques
- ✅ **Reproducible** - Set random seeds, version control ready
- ✅ **Professional Structure** - Industry-standard organization

## Bias Analysis

To check for bias and accuracy in your ML model:

1. **Enable bias analysis** in `configs/config.yaml`:
   ```yaml
   bias_analysis:
     enabled: true
     protected_attribute: "gender"  # Your protected attribute column
   ```

2. **Run training** - Bias analysis runs automatically:
   ```bash
   python src/train.py --config configs/config.yaml
   ```

3. **Check results**:
   - `results/bias_analysis_report.txt` - Detailed bias metrics
   - `results/plots/bias_analysis.png` - Visualizations

📖 **See `HOW_TO_APPLY_BIAS_ANALYSIS.md` for quick guide**

## Author

[Your Name]

## License

[Specify license if applicable]
