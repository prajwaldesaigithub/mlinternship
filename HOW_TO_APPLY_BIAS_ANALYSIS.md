# 🎯 How to Apply Bias Analysis to Any ML Problem

## Quick Answer

**If someone asks you to check bias and accuracy for a different ML problem, here's what to do:**

---

## 📋 3 Simple Steps

### Step 1: Update Configuration File

Edit `configs/config.yaml`:

```yaml
# Enable bias analysis
bias_analysis:
  enabled: true  # ← Change from false to true
  protected_attribute: "your_protected_column"  # ← Your protected attribute name
```

### Step 2: Ensure Your Dataset Has Protected Attribute

Your dataset CSV must have a column for the protected attribute (e.g., gender, race, age_group).

**Example:**
```csv
feature1,feature2,gender,target
1.2,3.4,Male,0
2.1,4.5,Female,1
```

### Step 3: Run Training

```bash
python src/train.py --config configs/config.yaml
```

**That's it!** The system will automatically:
- ✅ Train the model
- ✅ Calculate accuracy metrics
- ✅ Analyze bias across groups
- ✅ Generate bias report and visualizations

---

## 📊 What You'll Get

After running, check:

1. **Terminal Output** - Quick bias summary
2. **`results/bias_analysis_report.txt`** - Detailed bias metrics
3. **`results/plots/bias_analysis.png`** - Visualizations
4. **`results/evaluation_report.txt`** - Accuracy metrics

---

## 🔧 Common Use Cases

### Use Case 1: Loan Approval

**Protected Attribute:** `gender`

**Config:**
```yaml
data:
  target_column: "loan_approved"
bias_analysis:
  enabled: true
  protected_attribute: "gender"
```

### Use Case 2: Hiring/Recruitment

**Protected Attribute:** `age_group`

**Config:**
```yaml
data:
  target_column: "hired"
bias_analysis:
  enabled: true
  protected_attribute: "age_group"
```

### Use Case 3: Medical Diagnosis

**Protected Attribute:** `gender` or `ethnicity`

**Config:**
```yaml
data:
  target_column: "diagnosis"
bias_analysis:
  enabled: true
  protected_attribute: "gender"
```

---

## 📖 Understanding the Results

### Bias Metrics Explained

1. **Demographic Parity Difference**
   - < 0.1 = FAIR ✅
   - 0.1-0.2 = MODERATE BIAS ⚠️
   - > 0.2 = HIGH BIAS ❌

2. **Equalized Odds**
   - Checks if TPR and FPR are similar across groups
   - Both differences < 0.1 = FAIR ✅

3. **Group Performance**
   - Shows accuracy, precision, recall for each group
   - Large differences indicate bias

---

## ⚠️ Important Notes

1. **Protected attribute is NOT used for prediction** - It's only used for analysis
2. **Works with binary classification** (0/1 targets)
3. **Dataset must have protected attribute column**

---

## 🐛 Troubleshooting

**"Protected attribute not found"**
- Check column name spelling in config
- Verify column exists in dataset

**"No bias detected"**
- Model might actually be fair
- Or protected attribute not correlated with predictions

---

## 📚 Full Documentation

For detailed guide with examples, see:
- **`BIAS_ANALYSIS_GUIDE.md`** - Complete guide with examples

---

**Remember:** Just enable bias analysis in config and run training - it's that simple! 🚀
