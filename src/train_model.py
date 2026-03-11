"""
Model Training Module
Trains and evaluates multiple ML models for sales forecasting
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
from typing import Tuple, Dict, Any
import os


class ModelTrainer:
    """Handles model training and evaluation"""
    
    def __init__(self, X_train: pd.DataFrame, X_test: pd.DataFrame, 
                 y_train: pd.Series, y_test: pd.Series):
        """
        Initialize trainer with train/test data
        
        Args:
            X_train: Training features
            X_test: Testing features
            y_train: Training target
            y_test: Testing target
        """
        self.X_train = X_train
        self.X_test = X_test
        self.y_train = y_train
        self.y_test = y_test
        self.models = {}
        self.predictions = {}
        self.metrics = {}
        
    def calculate_mape(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate Mean Absolute Percentage Error
        
        Args:
            y_true: Actual values
            y_pred: Predicted values
            
        Returns:
            MAPE value
        """
        return np.mean(np.abs((y_true - y_pred) / y_true)) * 100
    
    def evaluate_model(self, y_true: np.ndarray, y_pred: np.ndarray, 
                      model_name: str) -> Dict[str, float]:
        """
        Evaluate model performance using multiple metrics
        
        Args:
            y_true: Actual values
            y_pred: Predicted values
            model_name: Name of the model
            
        Returns:
            Dictionary of metrics
        """
        mae = mean_absolute_error(y_true, y_pred)
        rmse = np.sqrt(mean_squared_error(y_true, y_pred))
        mape = self.calculate_mape(y_true, y_pred)
        
        metrics = {
            'MAE': mae,
            'RMSE': rmse,
            'MAPE': mape
        }
        
        print(f"\n{model_name} Performance:")
        print(f"  MAE:  {mae:.2f}")
        print(f"  RMSE: {rmse:.2f}")
        print(f"  MAPE: {mape:.2f}%")
        
        return metrics
    
    def train_linear_regression(self) -> LinearRegression:
        """
        Train Linear Regression model
        
        Returns:
            Trained model
        """
        print("\nTraining Linear Regression...")
        model = LinearRegression()
        model.fit(self.X_train, self.y_train)
        
        y_pred = model.predict(self.X_test)
        self.models['Linear Regression'] = model
        self.predictions['Linear Regression'] = y_pred
        self.metrics['Linear Regression'] = self.evaluate_model(
            self.y_test, y_pred, 'Linear Regression'
        )
        
        return model
    
    def train_random_forest(self, n_estimators: int = 100, 
                           max_depth: int = 20, random_state: int = 42) -> RandomForestRegressor:
        """
        Train Random Forest model
        
        Args:
            n_estimators: Number of trees
            max_depth: Maximum depth of trees
            random_state: Random seed
            
        Returns:
            Trained model
        """
        print("\nTraining Random Forest...")
        model = RandomForestRegressor(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=random_state,
            n_jobs=-1
        )
        model.fit(self.X_train, self.y_train)
        
        y_pred = model.predict(self.X_test)
        self.models['Random Forest'] = model
        self.predictions['Random Forest'] = y_pred
        self.metrics['Random Forest'] = self.evaluate_model(
            self.y_test, y_pred, 'Random Forest'
        )
        
        return model
    
    def train_xgboost(self, n_estimators: int = 100, 
                     max_depth: int = 7, learning_rate: float = 0.1,
                     random_state: int = 42) -> XGBRegressor:
        """
        Train XGBoost model
        
        Args:
            n_estimators: Number of boosting rounds
            max_depth: Maximum tree depth
            learning_rate: Learning rate
            random_state: Random seed
            
        Returns:
            Trained model
        """
        print("\nTraining XGBoost...")
        model = XGBRegressor(
            n_estimators=n_estimators,
            max_depth=max_depth,
            learning_rate=learning_rate,
            random_state=random_state,
            n_jobs=-1
        )
        model.fit(self.X_train, self.y_train)
        
        y_pred = model.predict(self.X_test)
        self.models['XGBoost'] = model
        self.predictions['XGBoost'] = y_pred
        self.metrics['XGBoost'] = self.evaluate_model(
            self.y_test, y_pred, 'XGBoost'
        )
        
        return model
    
    def train_all_models(self) -> Dict[str, Any]:
        """
        Train all models and return results
        
        Returns:
            Dictionary containing models, predictions, and metrics
        """
        self.train_linear_regression()
        self.train_random_forest()
        self.train_xgboost()
        
        # Find best model
        best_model_name = min(self.metrics, key=lambda x: self.metrics[x]['RMSE'])
        print(f"\n{'='*50}")
        print(f"Best Model: {best_model_name}")
        print(f"{'='*50}")
        
        return {
            'models': self.models,
            'predictions': self.predictions,
            'metrics': self.metrics,
            'best_model': best_model_name
        }
    
    def save_model(self, model_name: str, filepath: str = 'models/best_model.pkl'):
        """
        Save trained model to disk
        
        Args:
            model_name: Name of the model to save
            filepath: Path to save the model
        """
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        joblib.dump(self.models[model_name], filepath)
        print(f"\nModel saved to {filepath}")
