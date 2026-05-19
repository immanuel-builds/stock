"""
DATA COLLECTION MODULE
-----------------------
This module is responsible for fetching historical stock market data from Yahoo Finance
and saving it to a CSV file for future use in the Machine Learning pipeline.

Tech Stack:
- yfinance: To interact with Yahoo Finance API.
- pandas: To handle data in tabular format (DataFrames).
"""

import yfinance as yf
import pandas as pd
import os

def fetch_stock_data(ticker, start_date, end_date):
    """
    Fetches historical stock data for a given ticker and date range.

    Args:
        ticker (str): The stock symbol (e.g., 'AAPL', 'RELIANCE.NS').
        start_date (str): Start date in YYYY-MM-DD format.
        end_date (str): End date in YYYY-MM-DD format.

    Returns:
        pd.DataFrame: A DataFrame containing the stock data, or None if an error occurs.
    """
    try:
        print(f"[*] Fetching data for {ticker} from {start_date} to {end_date}...")

        # yf.download() is a powerful function that fetches data from Yahoo Finance
        # It returns a pandas DataFrame
        data = yf.download(ticker, start=start_date, end=end_date)

        # Check if the data is empty
        if data.empty:
            print(f"[!] No data found for ticker '{ticker}'. Please check the symbol and dates.")
            return None

        print(f"[+] Successfully fetched {len(data)} rows of data.")
        return data

    except Exception as e:
        # Gracefully handling errors like internet connection or API issues
        print(f"[!] An error occurred during data fetching: {e}")
        return None

import requests

def check_internet():
    """
    Checks if there is an active internet connection by pinging Google.
    """
    try:
        requests.get("https://www.google.com", timeout=5)
        return True
    except (requests.ConnectionError, requests.Timeout):
        return False

def validate_ticker(ticker):
    """
    Validates if the stock ticker exists and has data.

    Args:
        ticker (str): The stock symbol to validate.

    Returns:
        bool: True if valid, False otherwise.
    """
    if not check_internet():
        print("[!] No internet connection detected. Please connect to the internet.")
        return False

    try:
        # Ticker object allows us to access stock info
        stock = yf.Ticker(ticker)
        # Attempt to get history for 1 day to see if it works
        hist = stock.history(period="1d")

        if hist.empty:
            return False
        return True
    except Exception:
        return False

def save_to_csv(df, filepath):
    """
    Saves the DataFrame to a CSV file.

    Args:
        df (pd.DataFrame): The data to save.
        filepath (str): The path where the CSV will be stored.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        # Save to CSV
        df.to_csv(filepath)
        print(f"[+] Data successfully saved to: {filepath}")
    except Exception as e:
        print(f"[!] Error saving data to CSV: {e}")

def display_stock_summary(df):
    """
    Displays basic information and statistics about the fetched data.

    Args:
        df (pd.DataFrame): The stock data DataFrame.
    """
    print("\n--- DATA SUMMARY ---")

    # Requirement: Display first 5 rows
    print("\n[First 5 Rows of the Dataset]")
    print(df.head())

    # Requirement: Display dataset shape
    print(f"\n[Dataset Shape]: {df.shape} (Rows, Columns)")

    # Requirement: Display column names
    print(f"\n[Column Names]: {list(df.columns)}")

    # Bonus: Display statistics
    print("\n[Basic Statistics]")
    print(df.describe())

    # Bonus: Show latest closing price
    # Multi-index columns might be returned by yf.download in newer versions
    # We'll try to handle both cases
    try:
        if isinstance(df.columns, pd.MultiIndex):
            latest_price = df['Close'].iloc[-1].values[0]
        else:
            latest_price = df['Close'].iloc[-1]
        print(f"\n[Latest Closing Price]: {latest_price:.2f}")
    except Exception:
        pass
