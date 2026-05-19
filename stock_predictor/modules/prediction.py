"""
MACHINE LEARNING PREDICTION MODULE
-----------------------------------
This module handles training, evaluation, and saving of ML models.
It uses regression algorithms to predict stock prices.

Models:
1. Linear Regression (Simple, baseline)
2. Random Forest Regressor (Ensemble, usually more accurate)

Evaluation Metrics:
- MAE (Mean Absolute Error)
- MSE (Mean Squared Error)
- RMSE (Root Mean Squared Error)
- R2 Score (Coefficient of Determination)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def train_models(X_train, y_train):
    """
    Trains Linear Regression and Random Forest models.
    """
    try:
        print("[*] Training Linear Regression model...")
        lr_model = LinearRegression()
        lr_model.fit(X_train, y_train)

        print("[*] Training Random Forest model...")
        rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
        rf_model.fit(X_train, y_train)

        print("[+] Model training completed.")
        return lr_model, rf_model
    except Exception as e:
        print(f"[!] Error during model training: {e}")
        return None, None

def evaluate_model(model, X_test, y_test, model_name="Model"):
    """
    Evaluates the model and returns metrics.
    """
    try:
        predictions = model.predict(X_test)

        mae = mean_absolute_error(y_test, predictions)
        mse = mean_squared_error(y_test, predictions)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, predictions)

        print(f"\n--- {model_name} Performance ---")
        print(f"MAE:  {mae:.4f}")
        print(f"MSE:  {mse:.4f}")
        print(f"RMSE: {rmse:.4f}")
        print(f"R2 Score: {r2:.4f}")

        return predictions, {"MAE": mae, "MSE": mse, "RMSE": rmse, "R2": r2}
    except Exception as e:
        print(f"[!] Error evaluating {model_name}: {e}")
        return None, None

def save_trained_model(model, filename):
    """
    Saves a trained model using joblib.
    """
    try:
        # Get absolute path to models directory
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        models_dir = os.path.join(base_dir, 'models')
        os.makedirs(models_dir, exist_ok=True)

        filepath = os.path.join(models_dir, filename)
        joblib.dump(model, filepath)
        print(f"[+] Model saved to: {filepath}")
    except Exception as e:
        print(f"[!] Error saving model: {e}")

def plot_predictions(y_actual, y_predicted, model_name, ticker):
    """
    Creates and saves a graph comparing actual vs predicted prices.
    """
    try:
        # Get absolute path to visualizations directory
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        viz_dir = os.path.join(base_dir, 'visualizations', 'prediction_graphs')
        os.makedirs(viz_dir, exist_ok=True)

        plt.figure(figsize=(12, 6))
        plt.plot(y_actual.values, label='Actual Price', color='blue', linewidth=2)
        plt.plot(y_predicted, label='Predicted Price', color='red', linestyle='--', linewidth=2)

        plt.title(f'{model_name} Predictions for {ticker}')
        plt.xlabel('Time (Test Days)')
        plt.ylabel('Stock Price')
        plt.legend()
        plt.grid(True, alpha=0.3)

        save_path = os.path.join(viz_dir, f'{model_name.lower().replace(" ", "_")}_results.png')
        plt.savefig(save_path)
        plt.close() # Close to free up memory
        print(f"[+] Graph saved to: {save_path}")
    except Exception as e:
        print(f"[!] Error creating plot: {e}")

def plot_error_distribution(y_actual, y_predicted, model_name):
    """
    Creates a histogram of prediction errors.
    """
    try:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        viz_dir = os.path.join(base_dir, 'visualizations', 'prediction_graphs')

        errors = y_actual.values.flatten() - y_predicted.flatten()

        plt.figure(figsize=(10, 5))
        plt.hist(errors, bins=25, color='gray', edgecolor='black', alpha=0.7)
        plt.title(f'Error Distribution - {model_name}')
        plt.xlabel('Prediction Error')
        plt.ylabel('Frequency')
        plt.grid(True, alpha=0.3)

        save_path = os.path.join(viz_dir, f'{model_name.lower().replace(" ", "_")}_errors.png')
        plt.savefig(save_path)
        plt.close()
        print(f"[+] Error distribution saved to: {save_path}")
    except Exception as e:
        print(f"[!] Error plotting errors: {e}")
