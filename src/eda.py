"""
Exploratory Data Analysis Module
Provides visualization and analysis functions
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Optional


class EDA:
    """Performs exploratory data analysis"""
    
    def __init__(self, data: pd.DataFrame):
        """
        Initialize EDA with data
        
        Args:
            data: DataFrame to analyze
        """
        self.data = data
        sns.set_style('whitegrid')
        
    def plot_sales_trend(self, save_path: Optional[str] = None):
        """
        Plot sales trend over time
        
        Args:
            save_path: Path to save the plot
        """
        plt.figure(figsize=(15, 6))
        
        daily_sales = self.data.groupby('Date')['Sales'].sum()
        
        plt.plot(daily_sales.index, daily_sales.values, linewidth=1)
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Total Sales', fontsize=12)
        plt.title('Sales Trend Over Time', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return plt
    
    def plot_seasonality(self, save_path: Optional[str] = None):
        """
        Visualize seasonality patterns
        
        Args:
            save_path: Path to save the plot
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Monthly sales
        monthly_sales = self.data.groupby(self.data['Date'].dt.month)['Sales'].mean()
        axes[0, 0].bar(monthly_sales.index, monthly_sales.values, color='skyblue')
        axes[0, 0].set_xlabel('Month')
        axes[0, 0].set_ylabel('Average Sales')
        axes[0, 0].set_title('Average Sales by Month')
        
        # Day of week sales
        dow_sales = self.data.groupby('DayOfWeek')['Sales'].mean()
        axes[0, 1].bar(dow_sales.index, dow_sales.values, color='lightcoral')
        axes[0, 1].set_xlabel('Day of Week (0=Monday)')
        axes[0, 1].set_ylabel('Average Sales')
        axes[0, 1].set_title('Average Sales by Day of Week')
        
        # Promo effect
        promo_sales = self.data.groupby('Promo')['Sales'].mean()
        axes[1, 0].bar(['No Promo', 'Promo'], promo_sales.values, color='lightgreen')
        axes[1, 0].set_ylabel('Average Sales')
        axes[1, 0].set_title('Sales: Promo vs No Promo')
        
        # Holiday effect
        holiday_sales = self.data.groupby('SchoolHoliday')['Sales'].mean()
        axes[1, 1].bar(['No Holiday', 'Holiday'], holiday_sales.values, color='plum')
        axes[1, 1].set_ylabel('Average Sales')
        axes[1, 1].set_title('Sales: School Holiday Effect')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return plt
    
    def plot_correlation_heatmap(self, save_path: Optional[str] = None):
        """
        Show correlation heatmap
        
        Args:
            save_path: Path to save the plot
        """
        plt.figure(figsize=(12, 8))
        
        # Select numeric columns
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        correlation = self.data[numeric_cols].corr()
        
        sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', 
                   center=0, square=True, linewidths=1)
        plt.title('Feature Correlation Heatmap', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return plt
    
    def generate_summary_stats(self) -> pd.DataFrame:
        """
        Generate summary statistics
        
        Returns:
            DataFrame with summary statistics
        """
        print("\n" + "="*50)
        print("DATASET SUMMARY")
        print("="*50)
        
        print(f"\nShape: {self.data.shape}")
        print(f"Date Range: {self.data['Date'].min()} to {self.data['Date'].max()}")
        print(f"Number of Stores: {self.data['Store'].nunique()}")
        print(f"\nSales Statistics:")
        print(self.data['Sales'].describe())
        
        return self.data.describe()
    
    def analyze_patterns(self):
        """
        Identify and print key sales patterns
        """
        print("\n" + "="*50)
        print("KEY SALES PATTERNS")
        print("="*50)
        
        # Best performing day
        best_day = self.data.groupby('DayOfWeek')['Sales'].mean().idxmax()
        print(f"\nBest performing day of week: {best_day}")
        
        # Promo impact
        promo_lift = (
            self.data[self.data['Promo']==1]['Sales'].mean() / 
            self.data[self.data['Promo']==0]['Sales'].mean() - 1
        ) * 100
        print(f"Promo sales lift: {promo_lift:.2f}%")
        
        # Top stores
        top_stores = self.data.groupby('Store')['Sales'].mean().nlargest(5)
        print(f"\nTop 5 stores by average sales:")
        print(top_stores)
