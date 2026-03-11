# 🚀 Quick Start Guide

## Step-by-Step Instructions

### 1. Verify Environment

Make sure your conda environment is activated:
```bash
conda activate aiBuild
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- pandas, numpy (data processing)
- scikit-learn, xgboost (machine learning)
- matplotlib, seaborn, plotly (visualization)
- streamlit (web dashboard)
- joblib (model saving)

### 3. Run the ML Pipeline

Execute the complete training pipeline:
```bash
python main.py
```

**What happens:**
- ✅ Loads data from `archive/train.csv`
- ✅ Preprocesses and cleans data
- ✅ Creates time-series features
- ✅ Trains 3 models (Linear Regression, Random Forest, XGBoost)
- ✅ Evaluates and compares models
- ✅ Saves best model to `models/`
- ✅ Generates visualizations in `visualizations/`
- ✅ Creates 30-day forecast in `data/`

**Expected runtime:** 5-15 minutes (depending on your system)

### 4. Launch Web Dashboard

After training completes, start the Streamlit app:
```bash
streamlit run app.py
```

Your browser will automatically open to `http://localhost:8501`

**Dashboard features:**
- 📊 Interactive data exploration
- 📈 Sales trend analysis
- 🎯 Model performance metrics
- 🔮 Store-specific forecasts
- 🚀 Future predictions (7-90 days)
- 📥 Download forecasts as CSV

### 5. Explore Results

Check the generated files:

**Models:**
```
models/
├── best_model.pkl          # Trained XGBoost model
└── feature_columns.pkl     # Feature names
```

**Visualizations:**
```
visualizations/
├── sales_trend.png         # Overall sales pattern
├── seasonality.png         # Monthly/weekly patterns
├── correlation_heatmap.png # Feature correlations
└── actual_vs_predicted.png # Model performance
```

**Forecasts:**
```
data/
└── future_forecast.csv     # 30-day predictions
```

## 🎯 Usage Examples

### Example 1: Quick Training and Prediction

```bash
# Train models
python main.py

# Launch dashboard
streamlit run app.py
```

### Example 2: Using Jupyter Notebook

```bash
# Start Jupyter
jupyter notebook

# Open notebooks/exploration.ipynb
# Run cells to explore data interactively
```

### Example 3: Custom Predictions in Python

```python
import joblib
import pandas as pd
from src.forecast import Forecaster

# Load trained model
model = joblib.load('models/best_model.pkl')
features = joblib.load('models/feature_columns.pkl')

# Create forecaster
forecaster = Forecaster(model, features)

# Make predictions on your data
predictions = forecaster.predict(your_data[features])
```

## 🔍 Troubleshooting

### Issue: Package not found
```bash
pip install <package_name>
```

### Issue: CUDA/GPU errors with XGBoost
```bash
# Install CPU-only version
pip install xgboost --no-binary xgboost
```

### Issue: Streamlit port already in use
```bash
# Use different port
streamlit run app.py --server.port 8502
```

### Issue: Memory error
Reduce data size in `main.py`:
```python
# Add after loading data
data = data.sample(frac=0.5)  # Use 50% of data
```

## 📊 Expected Output

After running `python main.py`, you should see:

```
======================================================================
SALES FORECASTING PROJECT - EXECUTION STARTED
======================================================================

======================================================================
STEP 1: DATA PREPROCESSING
======================================================================
Loading data from archive/train.csv...
Data loaded successfully. Shape: (1017209, 9)
Converting Date column to datetime...
Sorting data by date...
Handling missing values...
Cleaning data...
Preprocessing completed successfully!

======================================================================
STEP 2: EXPLORATORY DATA ANALYSIS
======================================================================
...

======================================================================
STEP 5: MODEL TRAINING & EVALUATION
======================================================================

Training Linear Regression...
Linear Regression Performance:
  MAE:  1234.56
  RMSE: 1567.89
  MAPE: 15.23%

Training Random Forest...
Random Forest Performance:
  MAE:  1123.45
  RMSE: 1456.78
  MAPE: 13.45%

Training XGBoost...
XGBoost Performance:
  MAE:  1089.12
  RMSE: 1345.67
  MAPE: 12.34%

==================================================
Best Model: XGBoost
==================================================

======================================================================
EXECUTION COMPLETED SUCCESSFULLY!
======================================================================
```

## 🎨 Dashboard Preview

The Streamlit dashboard includes:

1. **Overview Page**
   - Total records, stores, date range
   - Average daily sales
   - Recent data preview

2. **Data Analysis Page**
   - Sales trends over time
   - Day-of-week patterns
   - Monthly seasonality
   - Promotion impact

3. **Model Performance Page**
   - MAE, RMSE, MAPE metrics
   - Model comparison charts
   - Feature importance

4. **Forecast Page**
   - Store selection
   - Actual vs predicted comparison
   - Store-specific metrics

5. **Future Prediction Page**
   - Customizable forecast horizon
   - Interactive predictions
   - Downloadable CSV reports

## 💡 Tips

1. **First time running?** Start with `python main.py` to train models
2. **Want to retrain?** Delete `models/*.pkl` and run `main.py` again
3. **Exploring data?** Use the Jupyter notebook in `notebooks/`
4. **Need help?** Check the full README.md for detailed documentation

## 🎉 You're Ready!

Your sales forecasting system is now set up and ready to use. Start with the dashboard to explore predictions, or dive into the code to customize the models.

**Happy forecasting! 📈**
