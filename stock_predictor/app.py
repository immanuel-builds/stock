"""
MAIN APPLICATION ENTRY POINT
-----------------------------
This script coordinates the data collection process by interacting with the user
and calling the appropriate functions from the data_collection module.
"""

from modules.data_collection import fetch_stock_data, validate_ticker, save_to_csv, display_stock_summary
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
        print("   MODULE 1: DATA COLLECTION COMPLETED          ")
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
