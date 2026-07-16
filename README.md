
# 🔬 FTIR Analysis Pipeline

A simple and clean **Python + Jupyter** pipeline for analyzing **FTIR spectroscopy** data. 📈✨

## ✨ Features
- 📥 Reads FTIR spectral data from CSV files
- 📊 Plots the full spectrum (wavenumber vs absorbance)
- 🧹 Smooths noise for clearer analysis
- 🔍 Detects peaks automatically
- 🏷️ Labels peaks with common functional-group ranges
- 💾 Exports results to CSV and saves a labeled figure
- 🧪 Includes sample data so you can test without your own instrument file

## 📂 Project Structure
- 📓 `FTIR_Analysis_Pipeline.ipynb` — Main Jupyter Notebook (step-by-step pipeline)
- 📁 `sample_data/sample_ftir.csv` — Demo spectrum 1
- 📁 `sample_data/test_sample_ftir.csv` — Demo spectrum 2 (for re-testing)
- 🐍 `make_sample_data.py` — Script to regenerate demo data
- 📦 `requirements.txt` — Python packages needed
- 📤 `results/` — Exported peak tables and plots (created when you run the notebook)

## ▶️ How to Use
1. ⬇️ Install the requirements (`pip install -r requirements.txt`)
2. 📓 Open `FTIR_Analysis_Pipeline.ipynb` in Jupyter Notebook
3. ▶️ Run the cells from top to bottom with **Shift + Enter**
4. 🚀 Start with **STEP 0** (setup), then continue through peak detection and export
5. 🔄 To test another file, change the CSV name in STEP 1, for example:
   ```python
   DATA_FILE = DATA_DIR / "test_sample_ftir.csv"
   ```
6. ✅ Check the `results/` folder for the CSV peak table and PNG figure

## 📊 Sample Output
The pipeline finds peak positions (cm⁻¹), absorbance values, and suggested labels such as:
- 💧 O–H stretch
- 🔗 C–H stretch
- ⚡ C=O stretch
- 🧩 C–O stretch

## 🛠️ Requirements
- 🐍 Python 3
- 📓 Jupyter Notebook
- 🔢 numpy
- 🐼 pandas
- 📉 matplotlib
- 📐 scipy

Install everything with:

```bash
pip install -r requirements.txt
```

## 👩‍💻 Author
**Nazanin Soleimani** 🌟

---

💡 Feel free to improve this further anytime! 🚀
