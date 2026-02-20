# ⚡ Quick Reference Card

## 🚀 Most Common Commands

| Task | Command |
|------|---------|
| **Setup (first time)** | `setup.bat` (Windows) or `setup.sh` (Linux/Mac) |
| **Activate venv** | `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac) |
| **Install deps** | `pip install -r requirements.txt` |
| **Generate sample data** | `python src/generate_sample_data.py` |
| **Train model** | `python src/train.py --config configs/config.yaml` |
| **Run demo** | `python demo.py` |
| **Start Jupyter** | `jupyter notebook` |

---

## 📊 Using Real Dataset

### 3 Steps:

1. **Place dataset:** `data/raw/your_file.csv`
2. **Edit config:** `configs/config.yaml`
   - `raw_data_path`: `"data/raw/your_file.csv"`
   - `target_column`: `"your_target_column"`
3. **Run:** `python src/train.py --config configs/config.yaml`

---

## 🔧 Dependency Management

### Do I need to install every time?

**NO!** Use virtual environment:

```bash
# Create once
python -m venv venv

# Activate every time you open terminal
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install once per venv
pip install -r requirements.txt
```

**Then:** Just activate venv and use the project!

---

## 📁 Where to Find Results

| Result | Location |
|--------|----------|
| Trained Model | `models/best_model.pkl` |
| Evaluation Report | `results/evaluation_report.txt` |
| Confusion Matrix | `results/plots/confusion_matrix.png` |
| ROC Curve | `results/plots/roc_curve.png` |

---

## ⚙️ Configuration Quick Edits

**File:** `configs/config.yaml`

| What to Change | Where |
|----------------|-------|
| Dataset path | `data.raw_data_path` |
| Target column | `data.target_column` |
| Model type | `model.name` |
| Test size | `data.test_size` |
| Scaling method | `preprocessing.scaling_method` |

---

## 🎯 Common Tasks

### Change Model
```yaml
# In configs/config.yaml
model:
  name: "logistic_regression"  # or "svm", "random_forest"
```

### Change Preprocessing
```yaml
# In configs/config.yaml
preprocessing:
  scaling_method: "minmax"  # or "standard", "robust"
  encoding_method: "one-hot"  # or "label"
```

### Use Different Dataset
```yaml
# In configs/config.yaml
data:
  raw_data_path: "data/raw/new_dataset.csv"
  target_column: "new_target"
```

---

## 🐛 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "Module not found" | Run `pip install -r requirements.txt` |
| "File not found" | Check path in `config.yaml` |
| "Target column not found" | Check column name spelling in config |
| "Python not recognized" | Make sure Python is installed and in PATH |

---

## 📚 Full Documentation

- **Detailed Setup:** `HOW_TO_RUN.md`
- **Real Dataset Guide:** `USING_REAL_DATASET.md`
- **Showcase Guide:** `SHOWCASE_GUIDE.md`
- **Project Structure:** `PROJECT_STRUCTURE.md`

---

**💡 Tip:** Bookmark this page for quick reference!
