# Stock Price Prediction Using Machine Learning

## Project Overview
This project aims to predict stock prices using historical market data and machine learning models. It is designed as a BCA final year project to demonstrate data collection, preprocessing, prediction, and visualization.

This repository contains **Module 1: Data Collection**, **Module 2: Data Preprocessing**, and **Module 3: ML Prediction**, which form a complete Machine Learning pipeline.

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

## Module 2: Data Preprocessing
The goal of this module is to transform raw stock data into a clean, machine-learning-ready format.

### Features
- **Data Cleaning**: Removes duplicates and handles missing values using forward fill.
- **Feature Engineering**: Selects key features (Open, High, Low, Close, Volume) and creates a 'Target' variable (Next Day Closing Price).
- **Data Scaling**: Normalizes data using `MinMaxScaler` to ensure all features are in the same range (0-1).
- **Data Splitting**: Divides the dataset into Training and Testing sets (80/20 split) to evaluate model performance later.

---

## Technical Explanations

### Why is Preprocessing Important?
Machine learning models are only as good as the data you give them. Raw data often contains noise, missing values, or outliers that can confuse the model. Preprocessing ensures:
1. **Consistency**: Data types are uniform.
2. **Accuracy**: Missing values don't break the training process.
3. **Performance**: Scaling helps models converge faster and perform better.

### Feature Engineering
Feature engineering is the process of using domain knowledge to create new variables (features) that help machine learning algorithms work better.
In this project, we create a **Target** variable by shifting the 'Close' price by -1. This means for today's data, we are trying to predict tomorrow's price.

### MinMaxScaler vs StandardScaler
- **MinMaxScaler**: Rescales the data to a fixed range, usually 0 to 1. Use this when you don't know the distribution of your data or when you know the distribution is not Gaussian (Normal). It is very common in Stock Price prediction.
- **StandardScaler**: Rescales data so that it has a mean of 0 and a standard deviation of 1. Use this when your data follows a Gaussian distribution.

### Train-Test Split
We split the data into two sets:
1. **Training Set**: Used to "teach" the model the patterns in the data.
2. **Testing Set**: Used to "test" the model on unseen data to see if it can actually predict accurately.
For stock data, we use `shuffle=False` during the split because the order of days matters (Time Series).

---

## Troubleshooting & Debugging (Module 2)

### Common Student Mistakes
1. **Data Leakage**: Scaling the entire dataset before splitting. Always `fit` the scaler on training data ONLY and then `transform` the test data.
2. **Shuffling Time Series**: Shuffling stock data breaks the chronological order, making the "Next Day" prediction logic invalid.
3. **Not Handling NaNs**: Missing values will cause errors in Scikit-Learn. Always use `df.ffill()` or `df.dropna()`.

---

## Future Scalability
The cleaned and split datasets in `data/processed/` are now ready for:
1. **Regression Models**: Linear Regression, Random Forest, or SVR.
2. **Deep Learning**: LSTM (Long Short-Term Memory) networks which are excellent for time-series data.
3. **Real-time systems**: This pipeline can be automated to fetch and clean data every day for live predictions.

## Module 3: Machine Learning Prediction
This module handles the training and evaluation of machine learning models to predict future stock prices.

### Features
- **Model Training**: Implements **Linear Regression** and **Random Forest Regressor**.
- **Performance Evaluation**: Calculates metrics like MAE, MSE, RMSE, and R² Score.
- **Data Visualization**: Generates Actual vs Predicted price charts and error distribution histograms.
- **Model Persistence**: Saves trained models as `.pkl` files for future reuse without retraining.

---

## Technical Explanations (Module 3)

### Supervised Learning & Regression
Supervised learning is where the model learns from labeled data (X features and y targets). Since we are predicting a continuous value (price), we use **Regression** algorithms.

### Evaluation Metrics
- **MAE (Mean Absolute Error)**: The average of the absolute differences between actual and predicted values. It tells us how much our predictions are off on average.
- **MSE (Mean Squared Error)**: Similar to MAE but squares the errors. It punishes larger errors more severely.
- **RMSE (Root Mean Squared Error)**: The square root of MSE. It brings the error unit back to the same unit as the target (Price).
- **R² Score**: Represents the proportion of variance for the target variable that's explained by the features. 1.0 is a perfect fit.

### Linear Regression vs Random Forest
- **Linear Regression**: A simple model that assumes a linear relationship between features and the target. It's a great baseline.
- **Random Forest**: An ensemble method that uses multiple decision trees to make a prediction. It can capture non-linear patterns and is usually more robust.

### Overfitting vs Underfitting
- **Overfitting**: When the model learns the training data *too well* (including the noise) and performs poorly on new test data. (High variance)
- **Underfitting**: When the model is too simple to learn the patterns even in the training data. (High bias)

---

## Complete ML Workflow
1. **Data Collection**: Fetch raw data from Yahoo Finance.
2. **Preprocessing**: Clean data, engineer features (Next Close target), and scale values.
3. **Splitting**: Divide into Train (80%) and Test (20%) sets.
4. **Training**: Let the model "learn" from the training set.
5. **Evaluation**: Test the model on the unseen test set and calculate metrics.
6. **Visualization**: Graphically compare actual vs predicted results.
7. **Saving**: Export the trained model for the final dashboard application.

---

## Troubleshooting & Debugging (Module 3)

### Common Student Mistakes
1. **Retraining every time**: In a real app, you should train once and save the model using `joblib`.
2. **Ignoring R² Score**: A high RMSE might look scary, but if the R² is high (e.g., > 0.90), the model is actually doing a good job of following the trend.
3. **Predicting the Past**: Always ensure your test set is chronologically *after* your training set in time-series projects.

---

## Future Scalability (Bonus: LSTM)
While we used Regression models here, state-of-the-art stock prediction often uses **LSTM (Long Short-Term Memory)** networks. LSTMs are a type of Recurrent Neural Network (RNN) that can "remember" long-term dependencies in sequence data, making them theoretically better for complex market trends.

---
**Project Developed by:** [Your Name]
**Course:** BCA Final Year Project
