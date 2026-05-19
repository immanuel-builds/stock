"""
MAIN APPLICATION ENTRY POINT
-----------------------------
This script coordinates the data collection process by interacting with the user
and calling the appropriate functions from the data_collection module.
"""

from modules.data_collection import fetch_stock_data, validate_ticker, save_to_csv, display_stock_summary
from modules.preprocessing import load_raw_data, clean_data, prepare_features_and_target, scale_data, split_and_save_data
from modules.prediction import train_models, evaluate_model, save_trained_model, plot_predictions, plot_error_distribution
import os

def main():
    print("==================================================")
    print("   STOCK PRICE PREDICTION - DATA COLLECTION      ")
    print("==================================================")

    # Step 1: User Input for Ticker
    ticker = input("\nEnter Stock Ticker (e.g., AAPL, TSLA, RELIANCE.NS): ").upper().strip()

    if not ticker:
        print("[!] Ticker cannot be empty. Exiting...")
        return

    # Step 2: Validate Ticker
    print(f"[*] Validating ticker: {ticker}...")
    if not validate_ticker(ticker):
        print(f"[!] Invalid ticker symbol '{ticker}' or no data available. Please check the symbol.")
        return
    print(f"[+] Ticker '{ticker}' is valid.")

    # Step 3: Date Range Input
    print("\nEnter Date Range (Format: YYYY-MM-DD)")
    start_date = input("Start Date: ").strip()
    end_date = input("End Date: ").strip()

    # Default dates if user leaves empty
    if not start_date: start_date = "2023-01-01"
    if not end_date: end_date = "2024-01-01"

    # Step 4: Fetch Data
    df = fetch_stock_data(ticker, start_date, end_date)

    if df is not None:
        # Step 5: Save Data
        # We save it in the data/ directory relative to this script
        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(base_dir, "data", "raw_stock_data.csv")
        save_to_csv(df, csv_path)

        # Step 6: Display Data
        display_stock_summary(df)

        print("\n==================================================")
        print("   MODULE 2: DATA PREPROCESSING                  ")
        print("==================================================")

        # Step 7: Load and Clean
        print("\n[*] Starting Preprocessing...")
        df_cleaned = clean_data(df)

        # Step 8: Feature Engineering
        X, y = prepare_features_and_target(df_cleaned)

        if X is not None and y is not None:
            # Step 9: Split and Save
            # This will save files to data/processed/
            X_train, X_test, y_train, y_test = split_and_save_data(X, y)

            # Step 10: Scaling (Bonus / Important for many ML models)
            X_train_scaled, X_test_scaled, scaler = scale_data(X_train, X_test)

            print("\n[✔] Preprocessing Module Completed Successfully!")
            print(f"[✔] Ready for Machine Learning Training.")

            print("\n==================================================")
            print("   MODULE 3: MACHINE LEARNING PREDICTION         ")
            print("==================================================")

            # Step 11: Train Models
            lr_model, rf_model = train_models(X_train_scaled, y_train)

            if lr_model and rf_model:
                # Step 12: Evaluate Linear Regression
                lr_preds, lr_metrics = evaluate_model(lr_model, X_test_scaled, y_test, "Linear Regression")
                plot_predictions(y_test, lr_preds, "Linear Regression", ticker)
                plot_error_distribution(y_test, lr_preds, "Linear Regression")
                save_trained_model(lr_model, "linear_regression.pkl")

                # Step 13: Evaluate Random Forest
                rf_preds, rf_metrics = evaluate_model(rf_model, X_test_scaled, y_test, "Random Forest")
                plot_predictions(y_test, rf_preds, "Random Forest", ticker)
                plot_error_distribution(y_test, rf_preds, "Random Forest")
                save_trained_model(rf_model, "random_forest.pkl")

                print("\n[✔] Prediction Module Completed Successfully!")
                print("[✔] Models and Visualization graphs generated.")

        print("\n==================================================")
        print("   ALL MODULES (1, 2, 3) COMPLETED              ")
        print("==================================================")
    else:
        print("[!] Failed to retrieve data. Please try again.")

if __name__ == "__main__":
    main()

# --- BEGINNER EXPLANATION ---
# 1. This file acts as the "Manager" of the module.
# 2. It takes inputs from the user (ticker, start date, end date).
# 3. It imports functions from 'modules/data_collection.py' to keep the code clean.
# 4. It handles the flow of the program: Input -> Validate -> Fetch -> Save -> Display.
# 5. The 'if __name__ == "__main__":' block ensures 'main()' only runs if this file is executed directly.
