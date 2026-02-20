# ❓ Frequently Asked Questions

## 🔧 Dependency Management

### Q: Do I need to install dependencies every time?

**A: NO!** Here's how it works:

#### Option 1: Virtual Environment (Recommended)

**Create once:**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

**Then every time you work:**
- Just activate the venv: `venv\Scripts\activate`
- Dependencies are already installed!
- No need to reinstall

**Benefits:**
- ✅ Isolated from other projects
- ✅ No conflicts
- ✅ Easy to delete (just remove venv folder)

#### Option 2: Global Installation

If you install globally (not recommended):
- Install once: `pip install -r requirements.txt`
- They stay installed until you uninstall Python
- ⚠️ Can cause conflicts with other projects

**Recommendation:** Always use virtual environment!

---

## 🎯 How to Showcase the Project

### For Presentations/Demos:

**Option 1: Pre-run Everything (Best for presentations)**
```bash
# Run once before presentation
python demo.py
```
Then show:
- Results folder with plots
- Evaluation report
- Trained model
- Configuration file

**Option 2: Live Demo**
```bash
# Run live during presentation
python demo.py
```
Shows the complete workflow in real-time.

### What to Show:

1. **Project Structure** (1 min)
   - Organized folders
   - Professional layout

2. **Configuration File** (1 min)
   - Easy to modify
   - No code changes needed

3. **Training Process** (2 min)
   - Run `python demo.py`
   - Show output

4. **Results** (3 min)
   - Evaluation metrics
   - Visualizations
   - Model file

### For Portfolio/GitHub:

1. **README.md** - Project overview
2. **Screenshots** - Results, plots, code
3. **Documentation** - All guides included
4. **Working Demo** - Can run immediately

---

## 📊 Using Real Datasets

### Quick Steps:

1. **Place your CSV file:**
   ```
   data/raw/your_dataset.csv
   ```

2. **Update config file (`configs/config.yaml`):**
   ```yaml
   data:
     raw_data_path: "data/raw/your_dataset.csv"
     target_column: "your_target_column_name"
   ```

3. **Run training:**
   ```bash
   python src/train.py --config configs/config.yaml
   ```

### Detailed Guide:

📖 **See `USING_REAL_DATASET.md` for:**
- Dataset format requirements
- Step-by-step instructions
- Real-world examples
- Troubleshooting
- Advanced usage

---

## 🚀 Quick Start for Others

### For Someone New to Your Project:

**Windows:**
```bash
# 1. Run setup script
setup.bat

# 2. Activate venv
venv\Scripts\activate

# 3. Run demo
python demo.py
```

**Linux/Mac:**
```bash
# 1. Run setup script
chmod +x setup.sh
./setup.sh

# 2. Activate venv
source venv/bin/activate

# 3. Run demo
python demo.py
```

**Manual Setup:**
```bash
# 1. Create venv
python -m venv venv

# 2. Activate
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Generate sample data
python src/generate_sample_data.py

# 5. Train model
python src/train.py --config configs/config.yaml
```

---

## 📁 Project Structure Explained

```
mlinternship/
├── data/
│   ├── raw/          ← Put your datasets here
│   └── processed/   ← Cleaned data (auto-generated)
├── models/           ← Trained models saved here
├── notebooks/        ← Jupyter notebooks for exploration
├── src/              ← Source code
│   ├── train.py      ← Main training script
│   └── utils/        ← Helper functions
├── configs/          ← Configuration files
│   └── config.yaml   ← Main config (edit this!)
├── results/          ← All outputs here
│   ├── plots/        ← Visualizations
│   └── evaluation_report.txt
├── requirements.txt  ← Dependencies list
└── README.md         ← Start here!
```

---

## 🎓 Common Use Cases

### Use Case 1: Quick Demo
```bash
python demo.py
```

### Use Case 2: Use Your Dataset
1. Place CSV in `data/raw/`
2. Edit `configs/config.yaml`
3. Run: `python src/train.py --config configs/config.yaml`

### Use Case 3: Experiment with Models
1. Edit `configs/config.yaml`
2. Change `model.name` to "logistic_regression" or "svm"
3. Run training again

### Use Case 4: Share with Others
1. Zip the project (exclude venv/)
2. Include all documentation
3. They run `setup.bat` or `setup.sh`

---

## 🐛 Troubleshooting

### "Module not found"
- **Solution:** Run `pip install -r requirements.txt`
- **Check:** Is venv activated?

### "File not found"
- **Solution:** Check path in `configs/config.yaml`
- **Check:** Is file in `data/raw/` folder?

### "Target column not found"
- **Solution:** Check column name spelling in config
- **Check:** Open CSV and verify column exists

### "Python not recognized"
- **Solution:** Install Python and add to PATH
- **Check:** Run `python --version`

### Poor model performance
- **Try:** Different model (change in config)
- **Try:** Different scaling method
- **Try:** More data or feature engineering

---

## 📚 Documentation Guide

| Need | Read This |
|------|-----------|
| First time setup | `HOW_TO_RUN.md` |
| Using your dataset | `USING_REAL_DATASET.md` |
| Showcasing project | `SHOWCASE_GUIDE.md` |
| Quick commands | `QUICK_REFERENCE.md` |
| Project structure | `PROJECT_STRUCTURE.md` |
| Quick start | `QUICK_REFERENCE.md` |

---

## 💡 Pro Tips

1. **Always use virtual environment** - Keeps things clean
2. **Save different configs** - For different experiments
3. **Document your changes** - Especially for real datasets
4. **Version control** - Use Git (exclude data/models)
5. **Test with sample data first** - Before using real data

---

## 🎯 Key Takeaways

✅ **Dependencies:** Install once per virtual environment  
✅ **Showcasing:** Pre-run or live demo both work  
✅ **Real Dataset:** 3 steps: place file, edit config, run  
✅ **Sharing:** Include setup scripts and documentation  

---

**Still have questions?** Check the detailed guides or review the code comments!
