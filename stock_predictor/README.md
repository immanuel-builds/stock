# Stock Price Prediction Using Machine Learning

## Project Overview
This project aims to predict stock prices using historical market data and machine learning models. It is designed as a BCA final year project to demonstrate data collection, preprocessing, prediction, and visualization.

This repository contains **Module 1: Data Collection**, which is the foundation of the ML pipeline.

## Module 1: Data Collection
The purpose of this module is to fetch historical stock data from Yahoo Finance and store it locally for further analysis.

### Features
- Input any stock ticker (e.g., AAPL, TSLA, RELIANCE.NS).
- Configurable date range for historical data.
- Validation of stock tickers.
- Automatic storage in CSV format.
- Display of data summary and statistics.

---

## Installation Steps
1. **Clone or Download** the project folder.
2. **Install Python** (Version 3.8 or higher recommended).
3. **Install Dependencies**:
   Open your terminal/command prompt and run:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run
Execute the main application script:
```bash
python app.py
```
Follow the on-screen prompts to enter the stock ticker and date range.

---

## Technical Explanations

### How `yfinance` Works
`yfinance` is a popular Python library that offers a threaded and Pythonic way to download market data from Yahoo Finance. It crawls the Yahoo Finance website to retrieve stock price history, dividends, and other financial data without requiring an official API key.

### Data Fetching Process
1. **Ticker Validation**: We use `yf.Ticker(symbol)` to check if the stock exists.
2. **Downloading**: The `yf.download(ticker, start, end)` function fetches historical data (Open, High, Low, Close, Volume) for the specified period.
3. **DataFrame**: The fetched data is returned as a Pandas DataFrame, which is a tabular data structure ideal for machine learning.

### Why CSV Storage?
- **Portability**: CSV files can be opened in Excel, Google Sheets, or any text editor.
- **Simplicity**: No complex database setup (like SQL) is required for this level of project.
- **ML Compatibility**: Most Machine Learning libraries (like Scikit-Learn) can easily load data from CSV files.

---

## Expected Output
When you run `app.py`, you should see:
1. Progress messages for validation and fetching.
2. A success message when the CSV is saved.
3. A summary table showing the first 5 rows of the data.
4. Dataset shape and basic statistics (mean, min, max, etc.).

**Sample Screenshot Description:**
> The terminal shows "Successfully fetched 250 rows of data" followed by a table with columns: Date, Open, High, Low, Close, Volume, and the message "Data successfully saved to: data/raw_stock_data.csv".

---

## Troubleshooting & Debugging

### Common Errors
1. **ModuleNotFoundError**: Occurs if you haven't run `pip install -r requirements.txt`.
2. **Empty Data/Ticker Error**: Occurs if the ticker symbol is typed incorrectly (e.g., `APPL` instead of `AAPL`) or if there is no data for the chosen date range.
3. **Internet Connection**: Since `yfinance` fetches data from the web, an active internet connection is mandatory.

### Debugging Tips
- Always check the ticker symbol on [Yahoo Finance](https://finance.yahoo.com) first.
- Use `print(df.head())` to see if data is being captured correctly before saving.
- Wrap API calls in `try-except` blocks to catch network errors gracefully.

---

## Future Scalability
This Data Collection module is the first step. Here is how it connects to future modules:
1. **Preprocessing**: The `raw_stock_data.csv` will be cleaned (handling missing values, adding technical indicators like Moving Averages).
2. **ML Prediction**: The cleaned data will be used to train models like LSTM (Long Short-Term Memory) or Linear Regression.
3. **Visualization**: Tools like Matplotlib or Streamlit will be used to create interactive charts from the saved data.

---
**Project Developed by:** [Your Name]
**Course:** BCA Final Year Project
