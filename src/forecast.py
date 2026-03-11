"""
Forecasting Module
Generates predictions and future forecasts
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Any, Tuple
import joblib


class Forecaster:
    """Handles forecasting and prediction visualization"""
    
    def __init__(self, model: Any, feature_columns: list):
        """
        Initialize forecaster with trained model
        
        Args:
            model: Trained ML model
            feature_columns: List of feature column names
        """
        self.model = model
        self.feature_columns = feature_columns
        
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """
        Generate predictions
        
        Args:
            X: Features DataFrame
            
        Returns:
            Array of predictions
        """
        return self.model.predict(X)
    
    def plot_predictions(self, y_true: pd.Series, y_pred: np.ndarray, 
                        dates: pd.Series, save_path: str = None):
        """
        Plot actual vs predicted sales
        
        Args:
            y_true: Actual sales values
            y_pred: Predicted sales values
            dates: Date values for x-axis
            save_path: Path to save the plot
        """
        plt.figure(figsize=(15, 6))
        
        # Sample data if too large
        if len(dates) > 1000:
            sample_idx = np.random.choice(len(dates), 1000, replace=False)
            sample_idx = np.sort(sample_idx)
            dates = dates.iloc[sample_idx]
            y_true = y_true.iloc[sample_idx]
            y_pred = y_pred[sample_idx]
        
        plt.plot(dates, y_true, label='Actual Sales', alpha=0.7, linewidth=1)
        plt.plot(dates, y_pred, label='Predicted Sales', alpha=0.7, linewidth=1)
        
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Sales', fontsize=12)
        plt.title('Actual vs Predicted Sales', fontsize=14, fontweight='bold')
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Plot saved to {save_path}")
        
        return plt
    
    def create_future_features(self, last_data: pd.DataFrame, 
                              days_ahead: int = 30) -> pd.DataFrame:
        """
        Create features for future predictions
        
        Args:
            last_data: Last known data point
            days_ahead: Number of days to forecast
            
        Returns:
            DataFrame with future features
        """
        future_dates = pd.date_range(
            start=last_data['Date'].max() + pd.Timedelta(days=1),
            periods=days_ahead,
            freq='D'
        )
        
        # Create base future dataframe
        stores = last_data['Store'].unique()
        future_data = []
        
        for store in stores:
            store_data = last_data[last_data['Store'] == store].iloc[-1:].copy()
            
            for date in future_dates:
                row = store_data.copy()
                row['Date'] = date
                row['year'] = date.year
                row['month'] = date.month
                row['day'] = date.day
                row['dayofweek'] = date.dayofweek
                row['quarter'] = date.quarter
                row['weekofyear'] = date.isocalendar()[1]
                
                future_data.append(row)
        
        future_df = pd.concat(future_data, ignore_index=True)
        
        # Use last known values for lag and rolling features
        for col in self.feature_columns:
            if col.startswith('lag_') or col.startswith('rolling_'):
                if col in last_data.columns:
                    future_df[col] = future_df['Store'].map(
                        last_data.groupby('Store')[col].last()
                    )
        
        return future_df
    
    def forecast_future(self, last_data: pd.DataFrame, 
                       days_ahead: int = 30) -> Tuple[pd.DataFrame, np.ndarray]:
        """
        Generate future forecasts
        
        Args:
            last_data: Last known data
            days_ahead: Number of days to forecast
            
        Returns:
            Tuple of (future_data, predictions)
        """
        print(f"\nGenerating {days_ahead}-day forecast...")
        
        future_data = self.create_future_features(last_data, days_ahead)
        
        # Ensure all required features are present
        X_future = future_data[self.feature_columns]
        
        predictions = self.predict(X_future)
        future_data['Predicted_Sales'] = predictions
        
        print(f"Forecast generated for {len(future_data)} store-day combinations")
        
        return future_data, predictions
    
    @staticmethod
    def load_model(filepath: str) -> Any:
        """
        Load saved model from disk
        
        Args:
            filepath: Path to saved model
            
        Returns:
            Loaded model
        """
        return joblib.load(filepath)
