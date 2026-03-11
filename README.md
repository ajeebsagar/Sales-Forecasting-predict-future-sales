# 📊 Sales Forecasting System

A complete end-to-end machine learning project for predicting future product sales using historical time-series data. This production-ready system helps businesses forecast demand and optimize inventory management.

## 🎯 Project Goal

Predict future product sales using historical time-series data to help businesses:
- Forecast demand accurately
- Optimize inventory levels
- Reduce stockouts and overstock situations
- Improve business planning and decision-making

## 📁 Project Structure

```
sales_forecasting_project/
│
├── archive/                    # Original dataset
│   ├── train.csv
│   ├── test.csv
│   └── store.csv
│
├── src/                        # Source code modules
│   ├── __init__.py
│   ├── preprocess.py          # Data preprocessing
│   ├── feature_engineering.py # Feature creation
│   ├── eda.py                 # Exploratory data analysis
│   ├── train_model.py         # Model training
│   └── forecast.py            # Forecasting logic
│
├── models/                     # Saved trained models
│   ├── best_model.pkl
│   └── feature_columns.pkl
│
├── visualizations/             # Generated plots
│   ├── sales_trend.png
│   ├── seasonality.png
│   ├── correlation_heatmap.png
│   └── actual_vs_predicted.png
│
├── data/                       # Processed data and forecasts
│   └── future_forecast.csv
│
├── notebooks/                  # Jupyter notebooks (optional)
│
├── main.py                     # Main execution script
├── app.py                      # Streamlit web application
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Conda environment (recommended)

### Installation

1. **Clone or download the project**

2. **Activate your conda environment**
```bash
conda activate aiBuild
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Running the Project

#### Option 1: Command Line Execution

Run the complete ML pipeline:
```bash
python main.py
```

This will:
- Load and preprocess data
- Perform exploratory data analysis
- Engineer time-series features
- Train multiple ML models (Linear Regression, Random Forest, XGBoost)
- Evaluate model performance
- Generate forecasts
- Save trained models and visualizations

#### Option 2: Interactive Web Dashboard

Launch the Streamlit application:
```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

The dashboard provides:
- Interactive data exploration
- Real-time predictions
- Store-specific forecasts
- Future sales predictions (7-90 days)
- Downloadable forecast reports

## 📊 Dataset

The project uses a retail sales dataset with the following columns:

| Column | Description |
|--------|-------------|
| Date | Transaction date |
| Store | Store identifier |
| DayOfWeek | Day of the week (0=Monday) |
| Sales | Sales amount (target variable) |
| Customers | Number of customers |
| Open | Store open status (0=closed, 1=open) |
| Promo | Promotion active (0=no, 1=yes) |
| StateHoliday | State holiday indicator |
| SchoolHoliday | School holiday indicator |

## 🔧 Features

### Data Preprocessing
- Automatic date conversion and sorting
- Missing value imputation
- Data cleaning (removes closed stores and zero sales)
- Outlier handling

### Feature Engineering
Time-series features created:
- **Temporal features**: year, month, day, dayofweek, quarter, weekofyear
- **Lag features**: lag_1, lag_7, lag_30 (previous sales values)
- **Rolling features**: rolling_mean_7, rolling_mean_14, rolling_mean_30
- **Promotion features**: promo_days_since
- **Holiday features**: is_state_holiday, is_school_holiday

### Machine Learning Models

Three models are trained and compared:

1. **Linear Regression**
   - Fast baseline model
   - Good for linear relationships

2. **Random Forest Regressor**
   - Handles non-linear patterns
   - Robust to outliers
   - Feature importance analysis

3. **XGBoost Regressor**
   - State-of-the-art gradient boosting
   - Best performance on time-series
   - Handles complex patterns

### Model Evaluation

Models are evaluated using time-series metrics:
- **MAE** (Mean Absolute Error): Average prediction error
- **RMSE** (Root Mean Squared Error): Penalizes large errors
- **MAPE** (Mean Absolute Percentage Error): Percentage-based error

### Train-Test Split

Uses time-based split (not random):
- **Training**: First 80% of timeline
- **Testing**: Last 20% of timeline

This ensures the model is tested on future data, mimicking real-world deployment.

## 📈 Visualizations

The system generates comprehensive visualizations:

1. **Sales Trend**: Overall sales pattern over time
2. **Seasonality Analysis**: 
   - Monthly sales patterns
   - Day-of-week effects
   - Promotion impact
   - Holiday effects
3. **Correlation Heatmap**: Feature relationships
4. **Actual vs Predicted**: Model performance visualization
5. **Future Forecast**: 30-day ahead predictions

## 🎨 Streamlit Dashboard Features

### Pages

1. **Overview**
   - Key metrics and statistics
   - Project description
   - Recent data preview

2. **Data Analysis**
   - Interactive sales trends
   - Seasonality patterns
   - Promotion impact analysis

3. **Model Performance**
   - Model comparison metrics
   - Feature importance
   - Performance visualizations

4. **Forecast**
   - Store-specific predictions
   - Actual vs predicted comparison
   - Store-level metrics

5. **Future Prediction**
   - Customizable forecast horizon (7-90 days)
   - Store selection
   - Downloadable forecasts
   - Summary statistics

## 🏗️ Design Principles

This project follows SOLID design principles:

### Single Responsibility Principle (SRP)
Each module has one clear purpose:
- `preprocess.py`: Data loading and cleaning only
- `feature_engineering.py`: Feature creation only
- `train_model.py`: Model training and evaluation only
- `forecast.py`: Prediction generation only

### Open/Closed Principle (OCP)
Classes are open for extension but closed for modification:
- Easy to add new models without changing existing code
- New features can be added to FeatureEngineer class

### Liskov Substitution Principle (LSP)
Models can be swapped without breaking the system:
- All models follow sklearn interface
- Forecaster works with any trained model

### Interface Segregation Principle (ISP)
Classes expose only necessary methods:
- Clean, focused public APIs
- No unnecessary dependencies

### Dependency Inversion Principle (DIP)
High-level modules don't depend on low-level details:
- Main script orchestrates but doesn't implement logic
- Easy to swap implementations

## 📦 Model Persistence

Trained models are saved using joblib:
- `models/best_model.pkl`: Best performing model
- `models/feature_columns.pkl`: Feature column names

Load saved model:
```python
import joblib
model = joblib.load('models/best_model.pkl')
feature_columns = joblib.load('models/feature_columns.pkl')
```

## 🔮 Making Predictions

### Using Python

```python
from src.forecast import Forecaster
import joblib
import pandas as pd

# Load model
model = joblib.load('models/best_model.pkl')
feature_columns = joblib.load('models/feature_columns.pkl')

# Create forecaster
forecaster = Forecaster(model, feature_columns)

# Prepare your data with required features
# X should have columns matching feature_columns

# Make predictions
predictions = forecaster.predict(X)

# Future forecast
future_data, future_predictions = forecaster.forecast_future(
    last_known_data, 
    days_ahead=30
)
```

### Using Streamlit App

1. Launch app: `streamlit run app.py`
2. Navigate to "Future Prediction" page
3. Select store and forecast horizon
4. Click "Generate Forecast"
5. Download results as CSV

## 📊 Performance Metrics

Expected performance (varies by dataset):
- **MAE**: ~1,000-1,500 (sales units)
- **RMSE**: ~1,200-1,800 (sales units)
- **MAPE**: ~10-15%

XGBoost typically performs best, followed by Random Forest and Linear Regression.

## 🛠️ Customization

### Adding New Features

Edit `src/feature_engineering.py`:
```python
def create_custom_features(self):
    # Add your custom features
    self.data['custom_feature'] = ...
    return self.data
```

### Adding New Models

Edit `src/train_model.py`:
```python
def train_custom_model(self):
    from your_library import YourModel
    model = YourModel()
    model.fit(self.X_train, self.y_train)
    # ... evaluation code
```

### Modifying Dashboard

Edit `app.py` to add new pages or visualizations.

## 🐛 Troubleshooting

### Common Issues

**Issue**: ModuleNotFoundError
```bash
# Solution: Install missing package
pip install <package_name>
```

**Issue**: Data not found
```bash
# Solution: Ensure data is in archive/ folder
# Check file path in main.py
```

**Issue**: Model not loading in Streamlit
```bash
# Solution: Run main.py first to train and save model
python main.py
```

**Issue**: Memory error with large dataset
```bash
# Solution: Reduce data size or increase system memory
# Or sample data in preprocessing step
```

## 📚 Dependencies

Core libraries:
- **pandas**: Data manipulation
- **numpy**: Numerical operations
- **scikit-learn**: ML models and metrics
- **xgboost**: Gradient boosting
- **matplotlib**: Static visualizations
- **seaborn**: Statistical visualizations
- **streamlit**: Web dashboard
- **plotly**: Interactive visualizations
- **joblib**: Model serialization

## 🎓 Learning Resources

- [Time Series Forecasting Guide](https://www.kaggle.com/learn/time-series)
- [XGBoost Documentation](https://xgboost.readthedocs.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)

## 🤝 Contributing

To extend this project:
1. Follow the existing code structure
2. Maintain SOLID principles
3. Add docstrings to new functions
4. Update README with new features

## 📝 License

This project is for educational and commercial use.

## 👨‍💻 Author

Built with ❤️ for data science and machine learning enthusiasts.

## 🎉 Acknowledgments

- Dataset: Retail sales data
- Inspiration: Real-world demand forecasting challenges
- Tools: Python data science ecosystem

---

## 🚀 Next Steps

After running the project:

1. **Analyze Results**: Review visualizations in `visualizations/` folder
2. **Experiment**: Try different model parameters
3. **Deploy**: Use the Streamlit app for production forecasting
4. **Extend**: Add more features or models
5. **Integrate**: Connect to your business systems

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the code comments
3. Consult the documentation links

---

**Happy Forecasting! 📈**
