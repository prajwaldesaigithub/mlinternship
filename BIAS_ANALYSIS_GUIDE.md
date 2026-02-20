# 🔍 Bias Analysis Guide - How to Apply to Any ML Problem

## Overview

This guide explains how to use the bias analysis feature to check for bias and accuracy in any machine learning problem.

---

## 🎯 What is Bias Analysis?

Bias analysis helps you understand if your model treats different groups fairly. It checks:

1. **Demographic Parity** - Are positive predictions distributed equally across groups?
2. **Equalized Odds** - Do different groups have similar true positive and false positive rates?
3. **Group Performance** - How does accuracy, precision, recall vary across groups?

---

## 🚀 Quick Start: Enable Bias Analysis

### Step 1: Update Configuration

Edit `configs/config.yaml`:

```yaml
bias_analysis:
  enabled: true  # ← Change to true
  protected_attribute: "gender"  # ← Your protected attribute column name
  save_plots: true
  generate_report: true
```

### Step 2: Ensure Your Dataset Has Protected Attribute

Your dataset must have a column representing the protected attribute (e.g., gender, race, age_group).

**Example dataset:**
```csv
feature_1,feature_2,gender,target
1.2,3.4,Male,0
2.1,4.5,Female,1
3.2,5.6,Male,0
...
```

### Step 3: Run Training

```bash
python src/train.py --config configs/config.yaml
```

The bias analysis will run automatically and generate:
- Bias analysis plots: `results/plots/bias_analysis.png`
- Bias report: `results/bias_analysis_report.txt`

---

## 📊 Understanding Bias Metrics

### 1. Demographic Parity (Statistical Parity)

**What it measures:** Whether positive predictions are distributed equally across groups.

**Interpretation:**
- **Difference < 0.1**: FAIR ✅
- **Difference 0.1-0.2**: MODERATE BIAS ⚠️
- **Difference > 0.2**: HIGH BIAS ❌

**Example:**
- Group A: 60% positive predictions
- Group B: 40% positive predictions
- Difference: 0.20 → MODERATE BIAS

### 2. Equalized Odds (Equal Opportunity)

**What it measures:** Whether true positive rate (TPR) and false positive rate (FPR) are similar across groups.

**Interpretation:**
- **Both TPR and FPR differences < 0.1**: FAIR ✅
- **Otherwise**: BIAS DETECTED ❌

**Example:**
- Group A: TPR = 0.85, FPR = 0.15
- Group B: TPR = 0.70, FPR = 0.30
- TPR Difference: 0.15 → BIAS DETECTED

### 3. Group Performance Metrics

Shows accuracy, precision, recall, F1-score for each group.

**Red flags:**
- Large accuracy differences between groups
- One group has much lower recall (missing more positives)
- One group has much higher false positive rate

---

## 🔧 Applying to Different ML Problems

### Example 1: Loan Approval

**Protected Attribute:** `gender` or `race`

**Dataset columns:**
- Features: `income`, `credit_score`, `employment_status`, etc.
- Protected: `gender` (Male/Female)
- Target: `loan_approved` (0/1)

**Config:**
```yaml
data:
  target_column: "loan_approved"
bias_analysis:
  enabled: true
  protected_attribute: "gender"
```

**What to check:**
- Are loan approvals distributed fairly across genders?
- Do both genders have similar false positive rates (incorrect approvals)?

---

### Example 2: Hiring/Recruitment

**Protected Attribute:** `age_group` or `gender`

**Dataset columns:**
- Features: `experience_years`, `education_level`, `skills_score`, etc.
- Protected: `age_group` (Young/Middle/Old)
- Target: `hired` (0/1)

**Config:**
```yaml
data:
  target_column: "hired"
bias_analysis:
  enabled: true
  protected_attribute: "age_group"
```

**What to check:**
- Are hiring rates similar across age groups?
- Do older candidates have lower true positive rates?

---

### Example 3: Medical Diagnosis

**Protected Attribute:** `gender` or `ethnicity`

**Dataset columns:**
- Features: `symptoms`, `test_results`, `age`, etc.
- Protected: `gender` (Male/Female/Other)
- Target: `diagnosis` (0/1)

**Config:**
```yaml
data:
  target_column: "diagnosis"
bias_analysis:
  enabled: true
  protected_attribute: "gender"
```

**What to check:**
- Are diagnoses distributed fairly?
- Do all genders have similar false negative rates (missed diagnoses)?

---

### Example 4: Credit Scoring

**Protected Attribute:** `race` or `zip_code`

**Dataset columns:**
- Features: `payment_history`, `debt_ratio`, `credit_history_length`, etc.
- Protected: `race` (White/Black/Hispanic/Asian)
- Target: `credit_score_category` (0=Low, 1=High)

**Config:**
```yaml
data:
  target_column: "credit_score_category"
bias_analysis:
  enabled: true
  protected_attribute: "race"
```

**What to check:**
- Are high credit scores distributed fairly?
- Do different races have similar false positive rates?

---

### Example 5: College Admissions

**Protected Attribute:** `socioeconomic_status` or `gender`

**Dataset columns:**
- Features: `gpa`, `test_scores`, `extracurriculars`, etc.
- Protected: `socioeconomic_status` (Low/Medium/High)
- Target: `admitted` (0/1)

**Config:**
```yaml
data:
  target_column: "admitted"
bias_analysis:
  enabled: true
  protected_attribute: "socioeconomic_status"
```

**What to check:**
- Are admission rates similar across socioeconomic groups?
- Do low-SES students have lower true positive rates?

---

## 📋 Step-by-Step: Applying to Your Problem

### Step 1: Identify Protected Attribute

Ask yourself:
- What groups might be treated unfairly?
- What attribute could cause bias? (gender, race, age, location, etc.)

### Step 2: Prepare Dataset

Ensure your dataset has:
- ✅ Protected attribute column (categorical: Male/Female, White/Black, etc.)
- ✅ Target column (binary: 0/1)
- ✅ Feature columns (for prediction)

### Step 3: Update Config

```yaml
data:
  raw_data_path: "data/raw/your_dataset.csv"
  target_column: "your_target_column"

bias_analysis:
  enabled: true
  protected_attribute: "your_protected_attribute_column"
```

### Step 4: Run Analysis

```bash
python src/train.py --config configs/config.yaml
```

### Step 5: Review Results

Check:
1. `results/bias_analysis_report.txt` - Detailed metrics
2. `results/plots/bias_analysis.png` - Visualizations
3. Terminal output - Quick summary

### Step 6: Interpret Findings

**If bias detected:**
- Review feature importance
- Check for proxy variables (features correlated with protected attribute)
- Consider fairness-aware algorithms
- Collect more balanced data
- Use post-processing techniques

---

## 🎨 Understanding the Visualizations

### Plot 1: Positive Prediction Rate by Group
- Shows if predictions are distributed fairly
- Bars should be similar height for fairness

### Plot 2: Accuracy by Group
- Shows performance differences
- Large differences indicate bias

### Plot 3: TPR and FPR by Group
- Shows equalized odds
- Bars should be similar for fairness

### Plot 4: Confusion Matrix by Group
- Shows prediction patterns
- Compare true positives/false positives across groups

---

## ⚠️ Important Notes

### Protected Attribute is NOT Used for Prediction

The protected attribute is:
- ✅ Used for bias analysis
- ❌ NOT used as a feature for prediction

This ensures we're measuring bias, not using it for predictions.

### Binary Classification Only

Current implementation supports:
- ✅ Binary classification (0/1 targets)
- ❌ Multi-class classification (needs modification)

### Multiple Protected Attributes

To analyze multiple attributes:
1. Run analysis separately for each attribute
2. Create separate config files
3. Compare results

---

## 🔍 Troubleshooting

### "Protected attribute not found"

**Solution:**
- Check column name spelling in config
- Verify column exists in dataset
- Check for typos (case-sensitive)

### "No groups detected"

**Solution:**
- Ensure protected attribute has at least 2 unique values
- Check for missing values
- Verify data type (should be categorical)

### "Bias analysis shows no difference"

**Possible reasons:**
- Model is actually fair
- Protected attribute not correlated with target
- Dataset is balanced
- Model doesn't use biased features

---

## 📚 Example Workflow

```bash
# 1. Prepare dataset with protected attribute
#    Place in: data/raw/loan_data.csv
#    Columns: income, credit_score, gender, loan_approved

# 2. Update config
#    Edit configs/config.yaml:
#    - target_column: "loan_approved"
#    - protected_attribute: "gender"
#    - enabled: true

# 3. Run analysis
python src/train.py --config configs/config.yaml

# 4. Review results
#    - Check terminal output
#    - Open results/bias_analysis_report.txt
#    - View results/plots/bias_analysis.png

# 5. Interpret and act
#    - If bias detected: investigate features, retrain, or use fairness techniques
#    - If fair: document findings
```

---

## 🎓 Best Practices

1. **Always analyze bias** for sensitive applications
2. **Document findings** in your reports
3. **Compare multiple models** - some may be more fair
4. **Consider context** - what's acceptable depends on use case
5. **Iterate** - bias analysis is an ongoing process

---

## 📖 Additional Resources

- **Demographic Parity**: Ensures equal positive prediction rates
- **Equalized Odds**: Ensures equal TPR and FPR
- **Fairness Metrics**: Multiple definitions exist, choose based on context

---

**Remember:** Bias analysis helps you build fairer models and make informed decisions!
