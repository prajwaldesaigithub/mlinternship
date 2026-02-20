# 📚 Understanding Types of Bias in Machine Learning

## Overview

This document explains the different types of bias that can occur in machine learning models, as required for comprehensive bias analysis.

---

## 1. Algorithmic Bias

Algorithmic bias occurs when the machine learning algorithm itself introduces or amplifies bias. It can manifest in three main forms:

### 1.1 Representation Bias

**Definition:** Occurs when the training data does not adequately represent all groups or classes, leading to underrepresentation or misrepresentation.

**Examples:**
- Dataset contains 80% male samples and 20% female samples
- Certain demographic groups are underrepresented in training data
- Geographic bias: data from certain regions is missing

**Impact:**
- Model performs poorly on underrepresented groups
- Predictions favor overrepresented groups
- Unfair outcomes for minority groups

**Detection:**
- Check group distribution in dataset
- Analyze performance metrics per group
- Compare sample sizes across protected attributes

**Mitigation:**
- Collect more balanced data
- Use reweighting techniques
- Apply data augmentation
- Undersample majority groups or oversample minority groups

---

### 1.2 Measurement Bias

**Definition:** Arises from errors or biases in data collection methods, leading to skewed or inaccurate data.

**Examples:**
- Biased survey questions
- Inconsistent data collection across groups
- Historical measurement errors perpetuated in data
- Labeling errors that favor certain groups

**Impact:**
- Model learns incorrect patterns
- Systematic errors in predictions
- Perpetuates historical biases

**Detection:**
- Analyze data collection methods
- Check for systematic errors
- Compare data quality across groups
- Review labeling consistency

**Mitigation:**
- Improve data collection methods
- Standardize measurement across groups
- Correct labeling errors
- Use multiple data sources

---

### 1.3 Evaluation Bias

**Definition:** Occurs if the evaluation metrics used are biased towards certain outcomes or fail to capture performance across all groups.

**Examples:**
- Using overall accuracy when groups have different base rates
- Not evaluating performance per group
- Using metrics that don't account for fairness
- Ignoring false positive/negative rates across groups

**Impact:**
- Model appears fair when it's not
- Biases go undetected
- Unfair models deployed to production

**Detection:**
- Evaluate metrics per group
- Use fairness-aware metrics
- Compare performance across groups
- Analyze confusion matrices per group

**Mitigation:**
- Use group-wise evaluation metrics
- Implement fairness metrics (SPD, EOD, etc.)
- Set fairness constraints in evaluation
- Monitor performance continuously

---

## 2. Outcome Bias

Outcome bias refers to biases that manifest in the model's predictions and outcomes, regardless of the algorithm used.

### 2.1 Historical Bias

**Definition:** Reflects biases present in historical data that the model learns and perpetuates.

**Examples:**
- Historical hiring data showing gender bias
- Past loan approval patterns with racial bias
- Historical medical diagnoses with demographic disparities
- Legacy data reflecting past discriminatory practices

**Impact:**
- Model perpetuates historical inequalities
- Past discrimination encoded in predictions
- Difficult to detect without bias analysis
- Unfair outcomes continue over time

**Detection:**
- Compare model predictions to historical patterns
- Analyze if model replicates historical biases
- Check correlation with historical data patterns
- Evaluate if bias exists in training data

**Mitigation:**
- Remove biased historical patterns
- Use fairness constraints during training
- Apply bias mitigation techniques
- Regularly retrain with updated, fair data

---

### 2.2 Emergent Bias

**Definition:** Arises from unintended interactions within the model's architecture or training process, even when training data appears fair.

**Examples:**
- Model learns proxy variables correlated with protected attributes
- Feature interactions create unexpected bias
- Optimization process favors certain groups
- Model complexity introduces bias

**Impact:**
- Bias emerges despite fair training data
- Difficult to predict or detect
- May worsen over time
- Unfair outcomes from seemingly fair models

**Detection:**
- Analyze feature importance
- Check for proxy variables
- Monitor bias metrics over time
- Test model on diverse scenarios

**Mitigation:**
- Remove proxy variables
- Use fairness-aware algorithms
- Regular bias monitoring
- Apply post-processing adjustments

---

## 3. How Our Project Addresses These Bias Types

### Representation Bias
- ✅ **Detection:** Group performance analysis shows if groups are underrepresented
- ✅ **Mitigation:** Reweighting and preprocessing techniques balance representation

### Measurement Bias
- ✅ **Detection:** Data quality checks and group-wise analysis
- ✅ **Mitigation:** Data preprocessing and balanced sampling

### Evaluation Bias
- ✅ **Detection:** Multiple fairness metrics (SPD, EOD) evaluated per group
- ✅ **Mitigation:** Comprehensive group-wise evaluation reports

### Historical Bias
- ✅ **Detection:** Bias analysis reveals if model perpetuates historical patterns
- ✅ **Mitigation:** Bias mitigation techniques reduce historical bias impact

### Emergent Bias
- ✅ **Detection:** Feature analysis and bias metrics detect emergent patterns
- ✅ **Mitigation:** Post-processing and fairness constraints address emergent bias

---

## 4. Fairness Metrics Used

### Statistical Parity Difference (SPD)
- Measures difference in positive prediction rates across groups
- Detects representation and outcome bias

### Equalized Odds Difference (EOD)
- Measures difference in TPR and FPR across groups
- Detects evaluation and emergent bias

### Disparate Impact Ratio (DIR)
- Ratio of outcomes between groups
- Detects historical and measurement bias

### Group Performance Metrics
- Accuracy, precision, recall per group
- Detects all types of bias

---

## 5. Best Practices

1. **Always analyze bias** - Don't assume fairness
2. **Use multiple metrics** - No single metric captures all bias
3. **Monitor continuously** - Bias can emerge over time
4. **Document findings** - Track bias analysis results
5. **Iterate and improve** - Bias mitigation is ongoing

---

## References

- Fairness definitions from ML fairness literature
- Bias types based on algorithmic fairness research
- Metrics aligned with industry standards (SPD, EOD, DIR)
