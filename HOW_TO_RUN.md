# How to Run the Project - Step by Step Guide

## Important: These are TERMINAL/COMMAND PROMPT commands, not files!

All commands below should be run in your **Terminal** (PowerShell, Command Prompt, or Git Bash) while you're in the project directory.

---

## Step 1: Open Terminal in Project Directory

1. Navigate to your project folder: `C:\Users\Prajwal\Desktop\mlinternship`
2. Open PowerShell or Command Prompt in this folder
   - Right-click in the folder → "Open PowerShell here" or "Open in Terminal"

---

## Step 2: Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

**Activate the virtual environment:**
- **Windows PowerShell:**
  ```bash
  venv\Scripts\Activate.ps1
  ```
- **Windows Command Prompt:**
  ```bash
  venv\Scripts\activate.bat
  ```

You should see `(venv)` at the beginning of your command line.

---

## Step 3: Install Dependencies

**Command to run:**
```bash
pip install -r requirements.txt
```

This reads the `requirements.txt` file and installs all necessary Python packages.

**Expected output:** You'll see packages being downloaded and installed.

---

## Step 4: Generate Sample Data (Optional - if you don't have your own dataset)

**Command to run:**
```bash
python src/generate_sample_data.py
```

This creates a sample dataset at `data/raw/dataset.csv` for testing.

**Expected output:**
```
Sample dataset generated: 1000 samples, 12 features
Saved to: data/raw/dataset.csv

Target distribution:
0    500
1    500
```

---

## Step 5: Update Configuration File

**File to edit:** `configs/config.yaml`

Open this file in any text editor and update:
- `target_column: "target"` - This should match your dataset's target column name
- If using sample data, keep it as `"target"`

---

## Step 6: Run the Training Pipeline

**Command to run:**
```bash
python src/train.py --config configs/config.yaml
```

This will:
1. Load your data
2. Preprocess it
3. Train the model
4. Evaluate performance
5. Save results

**Expected output:** You'll see progress messages like:
```
Dataset loaded: 1000 samples, 12 features
=== Preprocessing Data ===
Handling missing values...
...
=== Training Model ===
Training random_forest...
...
=== Evaluating Model ===
Model Performance Metrics:
  accuracy: 0.8500
  f1_score: 0.8500
...
```

---

## Step 7: View Results

After training completes, check these locations:

1. **Trained Model:** `models/best_model.pkl`
2. **Plots:** `results/plots/confusion_matrix.png` and `results/plots/roc_curve.png`
3. **Report:** `results/evaluation_report.txt`

---

## Quick Test Run (All Steps Together)

If you want to test everything quickly:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Generate sample data
python src/generate_sample_data.py

# 3. Run training
python src/train.py --config configs/config.yaml
```

---

## Troubleshooting

### "python is not recognized"
- Make sure Python is installed and added to PATH
- Try `python3` instead of `python`

### "ModuleNotFoundError"
- Make sure you installed dependencies: `pip install -r requirements.txt`
- Make sure virtual environment is activated

### "FileNotFoundError: data/raw/dataset.csv"
- Run `python src/generate_sample_data.py` first
- Or place your own dataset in `data/raw/` folder

### "Target column not found"
- Update `target_column` in `configs/config.yaml` to match your dataset

---

## Using Your Own Dataset

1. Place your CSV file in `data/raw/` folder
2. Update `configs/config.yaml`:
   - Change `raw_data_path` to your file name
   - Change `target_column` to your target column name
3. Run: `python src/train.py --config configs/config.yaml`
