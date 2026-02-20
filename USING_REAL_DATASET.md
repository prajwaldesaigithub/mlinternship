# 📊 Using Real Datasets - Complete Guide

## Quick Start

1. **Place your dataset** in `data/raw/your_dataset.csv`
2. **Update config** in `configs/config.yaml`
3. **Run training**: `python src/train.py --config configs/config.yaml`

---

## Detailed Steps

### Step 1: Prepare Your Dataset

#### Dataset Format Requirements

✅ **Supported Format:** CSV (Comma-Separated Values)  
✅ **Encoding:** UTF-8 (recommended)  
✅ **Header:** First row should contain column names  
✅ **Target Column:** Should be clearly identifiable  

#### Example Dataset Structure

```csv
feature_1,feature_2,feature_3,category,target
1.2,3.4,5.6,A,0
2.1,4.5,6.7,B,1
3.2,5.6,7.8,A,0
...
```

#### Data Quality Checklist

- [ ] No special characters in column names (use underscores)
- [ ] Missing values are either empty or marked as NaN
- [ ] Target column contains only 0/1 for binary classification
- [ ] No duplicate rows (or acceptable if intentional)
- [ ] File size is reasonable (< 100MB for demo)

### Step 2: Place Dataset in Project

```bash
# Copy your dataset file to:
data/raw/your_dataset_name.csv
```

**Example:**
```bash
# If your file is on Desktop
copy C:\Users\YourName\Desktop\my_data.csv data\raw\my_data.csv

# Or drag and drop into data/raw/ folder using File Explorer
```

### Step 3: Update Configuration File

Open `configs/config.yaml` and update these sections:

#### 3.1 Update Data Path

```yaml
data:
  raw_data_path: "data/raw/your_dataset_name.csv"  # ← Change this
  target_column: "target"  # ← Change to your target column name
```

**Common Target Column Names:**
- `target`
- `label`
- `class`
- `outcome`
- `y`
- `dependent_variable`
- `is_positive`
- `churn` (for customer churn)
- `survived` (for survival prediction)
- `diagnosis` (for medical diagnosis)

#### 3.2 Adjust Preprocessing (Optional)

Based on your dataset, you might want to change:

```yaml
preprocessing:
  handle_missing_values: true  # Set false if no missing values
  
  encoding_method: "one-hot"   # For categorical features
  # Options:
  # - "one-hot": Creates binary columns (recommended)
  # - "label": Converts to numbers (for tree-based models)
  
  scaling_method: "standard"   # For numerical features
  # Options:
  # - "standard": Mean=0, Std=1 (recommended)
  # - "minmax": Range 0-1
  # - "robust": Uses median (good for outliers)
```

#### 3.3 Choose Model

```yaml
model:
  name: "random_forest"  # Change if you prefer another model
  # Options:
  # - "random_forest": Good for most cases
  # - "logistic_regression": Fast, interpretable
  # - "svm": Good for complex patterns
```

### Step 4: Run Training

```bash
python src/train.py --config configs/config.yaml
```

---

## Real-World Examples

### Example 1: Customer Churn Dataset

**Dataset:** `customer_churn.csv`

**Columns:**
- `age`, `gender`, `tenure`, `monthly_charges`, `churn` (target)

**Config Update:**
```yaml
data:
  raw_data_path: "data/raw/customer_churn.csv"
  target_column: "churn"

preprocessing:
  encoding_method: "one-hot"  # For gender column
  scaling_method: "standard"   # For age, tenure, monthly_charges
```

### Example 2: Medical Diagnosis Dataset

**Dataset:** `patient_data.csv`

**Columns:**
- `age`, `blood_pressure`, `cholesterol`, `diagnosis` (target)

**Config Update:**
```yaml
data:
  raw_data_path: "data/raw/patient_data.csv"
  target_column: "diagnosis"

preprocessing:
  handle_missing_values: true
  scaling_method: "robust"  # Medical data often has outliers
```

### Example 3: Loan Approval Dataset

**Dataset:** `loan_applications.csv`

**Columns:**
- `income`, `credit_score`, `employment_status`, `loan_approved` (target)

**Config Update:**
```yaml
data:
  raw_data_path: "data/raw/loan_applications.csv"
  target_column: "loan_approved"

model:
  name: "logistic_regression"  # Good for interpretability in finance
```

---

## Handling Different Data Types

### Numerical Features

✅ **Automatically handled** - The pipeline will scale them based on your config.

### Categorical Features

**One-Hot Encoding (Recommended):**
```yaml
encoding_method: "one-hot"
```
- Creates binary columns for each category
- Example: `gender` → `gender_Male`, `gender_Female`

**Label Encoding:**
```yaml
encoding_method: "label"
```
- Converts categories to numbers
- Example: `A`, `B`, `C` → `0`, `1`, `2`
- Use only for tree-based models (Random Forest)

### Missing Values

**Option 1: Drop rows with missing values**
```yaml
handle_missing_values: true
```

**Option 2: Handle manually** (if you need custom logic)
- Edit `src/train.py` preprocessing function
- Add imputation logic

### Binary Classification Only

⚠️ **Current pipeline supports binary classification (0/1) only.**

For multi-class classification, you'll need to modify:
- `src/train.py` - Update evaluation metrics
- Model selection - Ensure model supports multi-class

---

## Troubleshooting

### Error: "Target column not found"

**Solution:**
1. Check column name spelling (case-sensitive)
2. Open dataset and verify target column exists
3. Update `target_column` in config

### Error: "FileNotFoundError"

**Solution:**
1. Verify file path in config matches actual location
2. Check file name spelling
3. Ensure file is in `data/raw/` folder

### Error: "ValueError: Unknown label type"

**Solution:**
- Your target column might have non-numeric values
- Convert to 0/1 before using
- Or update preprocessing code

### Poor Model Performance

**Try:**
1. Different models (change `model.name` in config)
2. Different scaling methods
3. Feature engineering (add new features)
4. Hyperparameter tuning (edit config)

### Memory Issues with Large Datasets

**Solutions:**
1. Use smaller sample: `df.sample(n=10000)`
2. Remove unnecessary columns
3. Use more efficient models (Logistic Regression)

---

## Advanced Usage

### Custom Preprocessing

Edit `src/train.py` → `preprocess_data()` function:

```python
def preprocess_data(df, config):
    # Your custom preprocessing here
    # Example: Feature engineering
    df['new_feature'] = df['feature1'] * df['feature2']
    
    # Then continue with existing preprocessing
    # ...
```

### Multiple Datasets

Create separate config files:

```bash
configs/
  ├── config.yaml          # Default
  ├── config_churn.yaml    # For churn dataset
  └── config_medical.yaml   # For medical dataset
```

Run with specific config:
```bash
python src/train.py --config configs/config_churn.yaml
```

### Hyperparameter Tuning

Edit `configs/config.yaml`:

```yaml
model:
  name: "random_forest"
  hyperparameters:
    random_forest:
      n_estimators: 200      # Increase for better performance
      max_depth: 15          # Adjust tree depth
      min_samples_split: 5   # Control overfitting
```

---

## Best Practices

1. **Always backup your original dataset**
2. **Document your target column meaning**
3. **Check data quality before training**
4. **Start with default settings, then tune**
5. **Save different configs for different experiments**
6. **Version control your configs** (not data files)

---

## Quick Reference

| Task | Command/File |
|------|--------------|
| Update dataset path | Edit `configs/config.yaml` → `raw_data_path` |
| Update target column | Edit `configs/config.yaml` → `target_column` |
| Change model | Edit `configs/config.yaml` → `model.name` |
| Run training | `python src/train.py --config configs/config.yaml` |
| View results | Check `results/` folder |

---

## Example Workflow

```bash
# 1. Place dataset
copy my_data.csv data\raw\my_data.csv

# 2. Update config.yaml
#    - raw_data_path: "data/raw/my_data.csv"
#    - target_column: "my_target"

# 3. Run training
python src/train.py --config configs/config.yaml

# 4. Check results
#    - models/best_model.pkl
#    - results/evaluation_report.txt
#    - results/plots/
```

---

**Need help?** Check `HOW_TO_RUN.md` or `README.md` for more details!
