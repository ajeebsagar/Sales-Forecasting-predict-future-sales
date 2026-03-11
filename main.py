"""
Main Execution Script for Sales Forecasting Project
Orchestrates the entire ML pipeline
"""

import pandas as pd
import numpy as np
import os
import warnings
warnings.filterwarnings('ignore')

from src.preprocess import DataPreprocessor
from src.feature_engineering import FeatureEngineer
from src.eda import EDA
from src.train_model import ModelTrainer
from src.forecast import Forecaster


def create_directories():
    """Create necessary project directories"""
    directories = ['data', 'models', 'notebooks', 'visualizations']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    print("Project directories created successfully!")


def time_based_split(data: pd.DataFrame, train_ratio: float = 0.8):
    """
    Perform time-based train-test split
    
    Args:
        data: Input DataFrame
        train_ratio: Ratio of data to use for training
        
    Returns:
        Tuple of (train_data, test_data)
    """
    split_index = int(len(data) * train_ratio)
    train_data = data.iloc[:split_index].copy()
    test_data = data.iloc[split_index:].copy()
    
    print(f"\nTrain-Test Split:")
    print(f"  Train: {len(train_data)} rows ({train_data['Date'].min()} to {train_data['Date'].max()})")
    print(f"  Test:  {len(test_data)} rows ({test_data['Date'].min()} to {test_data['Date'].max()})")
    
    return train_data, test_data


def main():
    """Execute the complete ML pipeline"""
    
    print("="*70)
    print("SALES FORECASTING PROJECT - EXECUTION STARTED")
    print("="*70)
    
    # Create directories
    create_directories()
    
    # Step 1: Data Preprocessing
    print("\n" + "="*70)
    print("STEP 1: DATA PREPROCESSING")
    print("="*70)
    
    preprocessor = DataPreprocessor('archive/train.csv')
    data = preprocessor.preprocess()
    
    # Step 2: Exploratory Data Analysis
    print("\n" + "="*70)
    print("STEP 2: EXPLORATORY DATA ANALYSIS")
    print("="*70)
    
    eda = EDA(data)
    eda.generate_summary_stats()
    eda.analyze_patterns()
    
    # Generate and save visualizations
    print("\nGenerating visualizations...")
    eda.plot_sales_trend(save_path='visualizations/sales_trend.png')
    print("  ✓ Sales trend plot saved")
    
    eda.plot_seasonality(save_path='visualizations/seasonality.png')
    print("  ✓ Seasonality plot saved")
    
    # Step 3: Feature Engineering
    print("\n" + "="*70)
    print("STEP 3: FEATURE ENGINEERING")
    print("="*70)
    
    feature_engineer = FeatureEngineer(data)
    data_with_features = feature_engineer.engineer_features()
    
    # Generate correlation heatmap after feature engineering
    eda_features = EDA(data_with_features)
    eda_features.plot_correlation_heatmap(save_path='visualizations/correlation_heatmap.png')
    print("  ✓ Correlation heatmap saved")
    
    # Step 4: Train-Test Split
    print("\n" + "="*70)
    print("STEP 4: TRAIN-TEST SPLIT (Time-Based)")
    print("="*70)
    
    train_data, test_data = time_based_split(data_with_features, train_ratio=0.8)
    
    # Prepare features and target
    feature_columns = [
        'Store', 'DayOfWeek', 'Promo', 'SchoolHoliday',
        'year', 'month', 'day', 'dayofweek', 'quarter', 'weekofyear',
        'lag_1', 'lag_7', 'lag_30',
        'rolling_mean_7', 'rolling_mean_14', 'rolling_mean_30',
        'promo_days_since', 'is_state_holiday', 'is_school_holiday'
    ]
    
    X_train = train_data[feature_columns]
    y_train = train_data['Sales']
    X_test = test_data[feature_columns]
    y_test = test_data['Sales']
    
    print(f"\nFeature shape: {X_train.shape}")
    print(f"Features used: {len(feature_columns)}")
    
    # Step 5: Model Training
    print("\n" + "="*70)
    print("STEP 5: MODEL TRAINING & EVALUATION")
    print("="*70)
    
    trainer = ModelTrainer(X_train, X_test, y_train, y_test)
    results = trainer.train_all_models()
    
    # Save best model
    best_model_name = results['best_model']
    trainer.save_model(best_model_name, 'models/best_model.pkl')
    
    # Save feature columns for future use
    import joblib
    joblib.dump(feature_columns, 'models/feature_columns.pkl')
    print("Feature columns saved to models/feature_columns.pkl")
    
    # Step 6: Forecasting on Test Set
    print("\n" + "="*70)
    print("STEP 6: FORECASTING ON TEST SET")
    print("="*70)
    
    forecaster = Forecaster(results['models'][best_model_name], feature_columns)
    test_predictions = forecaster.predict(X_test)
    
    # Plot predictions
    forecaster.plot_predictions(
        y_test, 
        test_predictions, 
        test_data['Date'],
        save_path='visualizations/actual_vs_predicted.png'
    )
    print("  ✓ Actual vs Predicted plot saved")
    
    # Step 7: Future Forecast (30 days)
    print("\n" + "="*70)
    print("STEP 7: FUTURE FORECAST (30 DAYS)")
    print("="*70)
    
    future_data, future_predictions = forecaster.forecast_future(
        data_with_features, 
        days_ahead=30
    )
    
    # Save future forecast
    future_data[['Date', 'Store', 'Predicted_Sales']].to_csv(
        'data/future_forecast.csv', 
        index=False
    )
    print("Future forecast saved to data/future_forecast.csv")
    
    # Summary
    print("\n" + "="*70)
    print("EXECUTION COMPLETED SUCCESSFULLY!")
    print("="*70)
    print(f"\nBest Model: {best_model_name}")
    print(f"Test RMSE: {results['metrics'][best_model_name]['RMSE']:.2f}")
    print(f"Test MAPE: {results['metrics'][best_model_name]['MAPE']:.2f}%")
    print(f"\nAll outputs saved to respective directories:")
    print("  • Models: models/")
    print("  • Visualizations: visualizations/")
    print("  • Forecasts: data/")
    print("\nRun 'streamlit run app.py' to launch the interactive dashboard!")


if __name__ == "__main__":
    main()
