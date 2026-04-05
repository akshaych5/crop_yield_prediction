# Crop Yield Prediction

A machine learning web application that predicts agricultural crop yield based on country, crop type, rainfall, temperature and pesticide usage.

## Project Structure
- `app.py` — Streamlit web application
- `crop_yield.ipynb` — Jupyter notebook with full ML pipeline
- `yield_df.csv` — Main dataset
- `requirements.txt` — All required libraries

## Note
The `venv` folder is not included in this repository as it is very large (500MB+).
Follow the steps below to set up the environment on your own machine.

## How to Run This Project

### Step 1 — Clone the repository
```bash
git clone https://github.com/akshaych5/crop_yield_prediction.git
cd crop_yield_prediction
```

### Step 2 — Create virtual environment
```bash
python -m venv venv
```

### Step 3 — Activate virtual environment
Windows:
```bash
venv\Scripts\activate
```
Mac/Linux:
```bash
source venv/bin/activate
```

### Step 4 — Install required libraries
```bash
pip install -r requirements.txt
```

### Step 5 — Run the web app
```bash
streamlit run app.py
```
