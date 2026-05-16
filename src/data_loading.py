"""
Data Loading and Cleaning Module
Loads and cleans the SOCR HeightWeight dataset
"""

import pandas as pd
import os


def load_data(data_path=None):
    """
    Load the SOCR HeightWeight dataset.
    
    Parameters:
    -----------
    data_path : str, optional
        Path to the CSV file. If None, uses default path.
    
    Returns:
    --------
    pandas.DataFrame : Cleaned dataset
    """
    if data_path is None:
        # Get the project root directory
        script_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(script_dir)
        data_path = os.path.join(project_root, 'data', 'SOCR-HeightWeight.csv')
    
    # Load dataset
    df = pd.read_csv(data_path)
    
    print(f"Dataset shape: {df.shape}")
    print("\nFirst 5 rows:")
    print(df.head())
    
    # Check for missing values
    print("\nMissing values:")
    print(df.isnull().sum())
    
    # Remove the Index column as it's not needed for analysis
    df = df.drop('Index', axis=1)
    
    # Check for outliers using IQR method
    height_outliers = detect_outliers(df['Height(Inches)'])
    weight_outliers = detect_outliers(df['Weight(Pounds)'])
    
    print(f"\nHeight outliers: {len(height_outliers)}")
    print(f"Weight outliers: {len(weight_outliers)}")
    
    return df


def detect_outliers(series):
    """
    Detect outliers using IQR method.
    
    Parameters:
    -----------
    series : pandas.Series
        Data series to check for outliers
    
    Returns:
    --------
    pandas.Series : Outliers in the series
    """
    Q1 = series.quantile(0.25)
    Q3 = series.quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = series[(series < lower_bound) | (series > upper_bound)]
    return outliers


def calculate_stats(series, name):
    """
    Calculate descriptive statistics for a variable.
    
    Parameters:
    -----------
    series : pandas.Series
        Data series
    name : str
        Name of the variable
    
    Returns:
    --------
    tuple : (n, mean, std, median)
    """
    n = len(series)
    mean = series.mean()
    std = series.std(ddof=1)  # Sample standard deviation
    median = series.median()
    
    print(f"\n{name} Statistics:")
    print(f"  Sample size (n): {n}")
    print(f"  Mean (x̄): {mean:.4f}")
    print(f"  Standard deviation (s): {std:.4f}")
    print(f"  Median: {median:.4f}")
    print(f"  Min: {series.min():.4f}")
    print(f"  Max: {series.max():.4f}")
    
    return n, mean, std, median
