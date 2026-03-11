"""
Data Preprocessing Module
Handles data loading, cleaning, and initial transformations
"""

import pandas as pd
import numpy as np
from typing import Tuple


class DataPreprocessor:
    """Handles all data preprocessing operations"""
    
    def __init__(self, filepath: str):
        """
        Initialize preprocessor with data file path
        
        Args:
            filepath: Path to the CSV data file
        """
        self.filepath = filepath
        self.data = None
        
    def load_data(self) -> pd.DataFrame:
        """
        Load dataset from CSV file
        
        Returns:
            Loaded DataFrame
        """
        print(f"Loading data from {self.filepath}...")
        self.data = pd.read_csv(self.filepath)
        print(f"Data loaded successfully. Shape: {self.data.shape}")
        return self.data
    
    def convert_date_column(self) -> pd.DataFrame:
        """
        Convert Date column to datetime format
        
        Returns:
            DataFrame with converted date column
        """
        print("Converting Date column to datetime...")
        self.data['Date'] = pd.to_datetime(self.data['Date'])
        return self.data
    
    def sort_by_date(self) -> pd.DataFrame:
        """
        Sort data by date in ascending order
        
        Returns:
            Sorted DataFrame
        """
        print("Sorting data by date...")
        self.data = self.data.sort_values('Date').reset_index(drop=True)
        return self.data
    
    def handle_missing_values(self) -> pd.DataFrame:
        """
        Handle missing values in the dataset
        
        Returns:
            DataFrame with handled missing values
        """
        print("Handling missing values...")
        missing_before = self.data.isnull().sum().sum()
        
        # Fill numeric columns with median
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if self.data[col].isnull().any():
                self.data[col].fillna(self.data[col].median(), inplace=True)
        
        # Fill categorical columns with mode
        categorical_cols = self.data.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if self.data[col].isnull().any():
                self.data[col].fillna(self.data[col].mode()[0], inplace=True)
        
        missing_after = self.data.isnull().sum().sum()
        print(f"Missing values handled: {missing_before} -> {missing_after}")
        return self.data
    
    def clean_data(self) -> pd.DataFrame:
        """
        Perform basic data cleaning operations
        
        Returns:
            Cleaned DataFrame
        """
        print("Cleaning data...")
        
        # Remove rows where store is closed (Open = 0)
        initial_rows = len(self.data)
        self.data = self.data[self.data['Open'] == 1].copy()
        
        # Remove rows with zero sales
        self.data = self.data[self.data['Sales'] > 0].copy()
        
        final_rows = len(self.data)
        print(f"Rows removed during cleaning: {initial_rows - final_rows}")
        
        return self.data
    
    def preprocess(self) -> pd.DataFrame:
        """
        Execute full preprocessing pipeline
        
        Returns:
            Fully preprocessed DataFrame
        """
        self.load_data()
        self.convert_date_column()
        self.sort_by_date()
        self.handle_missing_values()
        self.clean_data()
        
        print("Preprocessing completed successfully!")
        return self.data
