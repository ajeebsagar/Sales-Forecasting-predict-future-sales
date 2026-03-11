"""
Feature Engineering Module
Creates time-series features for sales forecasting
"""

import pandas as pd
import numpy as np
from typing import List


class FeatureEngineer:
    """Creates time-series features from raw data"""
    
    def __init__(self, data: pd.DataFrame):
        """
        Initialize feature engineer with preprocessed data
        
        Args:
            data: Preprocessed DataFrame
        """
        self.data = data.copy()
        
    def create_time_features(self) -> pd.DataFrame:
        """
        Create basic time-based features
        
        Returns:
            DataFrame with time features
        """
        print("Creating time-based features...")
        
        self.data['year'] = self.data['Date'].dt.year
        self.data['month'] = self.data['Date'].dt.month
        self.data['day'] = self.data['Date'].dt.day
        self.data['dayofweek'] = self.data['Date'].dt.dayofweek
        self.data['quarter'] = self.data['Date'].dt.quarter
        self.data['weekofyear'] = self.data['Date'].dt.isocalendar().week
        
        print("Time features created successfully!")
        return self.data
    
    def create_lag_features(self, lags: List[int] = [1, 7, 30]) -> pd.DataFrame:
        """
        Create lag features for sales
        
        Args:
            lags: List of lag periods to create
            
        Returns:
            DataFrame with lag features
        """
        print(f"Creating lag features for periods: {lags}...")
        
        # Sort by Store and Date to ensure proper lag calculation
        self.data = self.data.sort_values(['Store', 'Date']).reset_index(drop=True)
        
        for lag in lags:
            self.data[f'lag_{lag}'] = self.data.groupby('Store')['Sales'].shift(lag)
        
        print("Lag features created successfully!")
        return self.data
    
    def create_rolling_features(self, windows: List[int] = [7, 14, 30]) -> pd.DataFrame:
        """
        Create rolling mean features
        
        Args:
            windows: List of window sizes for rolling calculations
            
        Returns:
            DataFrame with rolling features
        """
        print(f"Creating rolling mean features for windows: {windows}...")
        
        for window in windows:
            self.data[f'rolling_mean_{window}'] = (
                self.data.groupby('Store')['Sales']
                .transform(lambda x: x.rolling(window=window, min_periods=1).mean())
            )
        
        print("Rolling features created successfully!")
        return self.data
    
    def create_promo_features(self) -> pd.DataFrame:
        """
        Create promotion-related features
        
        Returns:
            DataFrame with promo features
        """
        print("Creating promotion features...")
        
        # Days since last promo
        self.data['promo_days_since'] = (
            self.data.groupby('Store')['Promo']
            .transform(lambda x: x.groupby((x != x.shift()).cumsum()).cumcount())
        )
        
        print("Promotion features created successfully!")
        return self.data
    
    def create_holiday_features(self) -> pd.DataFrame:
        """
        Create holiday-related features
        
        Returns:
            DataFrame with holiday features
        """
        print("Creating holiday features...")
        
        # Convert StateHoliday to binary
        self.data['is_state_holiday'] = (self.data['StateHoliday'] != '0').astype(int)
        
        # School holiday is already binary
        self.data['is_school_holiday'] = self.data['SchoolHoliday'].astype(int)
        
        print("Holiday features created successfully!")
        return self.data
    
    def engineer_features(self) -> pd.DataFrame:
        """
        Execute full feature engineering pipeline
        
        Returns:
            DataFrame with all engineered features
        """
        self.create_time_features()
        self.create_lag_features()
        self.create_rolling_features()
        self.create_promo_features()
        self.create_holiday_features()
        
        # Drop rows with NaN values created by lag features
        initial_rows = len(self.data)
        self.data = self.data.dropna().reset_index(drop=True)
        final_rows = len(self.data)
        
        print(f"Rows dropped due to NaN in features: {initial_rows - final_rows}")
        print(f"Feature engineering completed! Final shape: {self.data.shape}")
        
        return self.data
