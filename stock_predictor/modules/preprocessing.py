"""
DATA PREPROCESSING MODULE
--------------------------
This module prepares raw stock data for Machine Learning.
It includes cleaning, feature engineering, and data scaling.

Tech Stack:
- pandas: For data manipulation.
- numpy: For numerical operations.
- scikit-learn: For scaling and splitting data.
"""

import pandas as pd
import numpy as np
import os
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.model_selection import train_test_split

def load_raw_data(filepath):
    """
    Loads raw stock data from a CSV file.
    """
    try:
        if not os.path.exists(filepath):
            print(f"[!] File not found: {filepath}")
            return None

        # We use index_col=0 because the first column is the Date index
        df = pd.read_csv(filepath, index_col=0, parse_dates=True)
        print(f"[+] Loaded {len(df)} rows from {filepath}")
        return df
    except Exception as e:
        print(f"[!] Error loading data: {e}")
        return None

def clean_data(df):
    """
    Cleans the dataset by handling missing values and duplicates.
    """
    if df is None: return None

    try:
        # 1. Remove duplicate rows
        initial_count = len(df)
        df = df.drop_duplicates()
        if len(df) < initial_count:
            print(f"[*] Removed {initial_count - len(df)} duplicate rows.")

        # 2. Handle missing values (NaN)
        # For stock data, we can use forward fill (pad) because today's price
        # is often similar to yesterday's if data is missing.
        if df.isnull().values.any():
            print("[*] Found missing values. Applying forward fill...")
            df = df.ffill()
            # If any NaNs remain at the beginning, we drop them
            df = df.dropna()

        # 3. Ensure chronological order
        df = df.sort_index()

        print("[+] Data cleaning completed.")
        return df
    except Exception as e:
        print(f"[!] Error cleaning data: {e}")
        return None

def prepare_features_and_target(df):
    """
    Creates the target variable (Next Day Closing Price).
    Selects important features.
    """
    if df is None: return None, None

    try:
        # Stock market data often has MultiIndex columns if using yfinance
        # We need to flatten it or select properly.
        # Let's simplify and ensure we have a clean DataFrame.

        # If columns are MultiIndex, let's just keep the price types
        if isinstance(df.columns, pd.MultiIndex):
            # This is a bit of feature engineering - choosing what columns matter
            df_selected = df.xs(df.columns[0][1], level=1, axis=1) # Get the ticker's data
        else:
            df_selected = df.copy()

        # Target: Predicting next day's 'Close' price
        # We shift the Close column UP by 1 day
        df_selected['Target'] = df_selected['Close'].shift(-1)

        # The last row will have a NaN Target because there's no "next day" for it
        # So we drop the last row
        df_selected = df_selected.dropna()

        # Features (X): Open, High, Low, Close, Volume
        features = ['Open', 'High', 'Low', 'Close', 'Volume']
        X = df_selected[features]

        # Target (y): The Next Day Close
        y = df_selected['Target']

        print(f"[+] Features and Target created. Features: {features}")
        return X, y
    except Exception as e:
        print(f"[!] Error in feature engineering: {e}")
        return None, None

def scale_data(X_train, X_test, scaler_type='minmax'):
    """
    Scales features to a fixed range (0-1) using MinMaxScaler or StandardScaler.
    """
    try:
        if scaler_type == 'minmax':
            scaler = MinMaxScaler(feature_range=(0, 1))
        else:
            scaler = StandardScaler()

        # IMPORTANT: Fit on training data ONLY to avoid data leakage
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)

        print(f"[+] Data scaled successfully using {scaler_type.upper()}.")
        return X_train_scaled, X_test_scaled, scaler
    except Exception as e:
        print(f"[!] Error scaling data: {e}")
        return None, None, None

def split_and_save_data(X, y, test_size=0.2, output_dir=None):
    """
    Splits data into training and testing sets and saves them as CSV.
    """
    try:
        if output_dir is None:
            # Default to data/processed relative to the project root
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            output_dir = os.path.join(base_dir, 'data', 'processed')

        # Create output directory
        os.makedirs(output_dir, exist_ok=True)

        # Split the data
        # shuffle=False is often preferred for time series data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, shuffle=False)

        # Save to CSV
        # Note: Scaled data is often numpy arrays, but we can save them using pandas
        pd.DataFrame(X_train).to_csv(os.path.join(output_dir, 'X_train.csv'), index=False)
        pd.DataFrame(X_test).to_csv(os.path.join(output_dir, 'X_test.csv'), index=False)
        pd.DataFrame(y_train).to_csv(os.path.join(output_dir, 'y_train.csv'), index=False)
        pd.DataFrame(y_test).to_csv(os.path.join(output_dir, 'y_test.csv'), index=False)

        print(f"[+] Datasets saved to {output_dir}/")
        print(f"    - X_train shape: {X_train.shape}")
        print(f"    - X_test shape: {X_test.shape}")

        return X_train, X_test, y_train, y_test
    except Exception as e:
        print(f"[!] Error splitting/saving data: {e}")
        return None, None, None, None
