# main.py - Entry point for Personal Finance Tracker

import tkinter as tk
from gui import FinanceTrackerApp
from helpers import add_transaction, display_transactions, calculate_summary, save_transactions, load_transactions, recursive_sum_expenses
import datetime

def cli_menu():
    """
    CLI menu for the finance tracker.
    """
    transactions = load_transactions()
    while True:
        print("\n--- Personal Finance Tracker ---")
        print("1. Add Transaction")
        print("2. View All Transactions")
        print("3. Show Summary")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == '1':
            desc = input("Description: ").strip()
            cat = input("Category: ").strip()
            amount = input("Amount: ").strip()
            ttype = input("Type (income/expense): ").strip().lower()
            date = input("Date (YYYY-MM-DD) or press Enter for today: ").strip()
            if not date:
                date = datetime.datetime.today().strftime('%Y-%m-%d')
            try:
                transactions = add_transaction(transactions, desc, cat, amount, ttype, date)
                print("Transaction added!")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == '2':
            display_transactions(transactions)
        elif choice == '3':
            total_income, total_expense, balance = calculate_summary(transactions)
            print(f"Total Income: ${total_income:.2f}")
            print(f"Total Expense: ${total_expense:.2f}")
            print(f"Balance: ${balance:.2f}")
            # Use recursion for total expenses
            total_exp_recursive = recursive_sum_expenses(transactions)
            print(f"Total Expenses (Recursive): ${total_exp_recursive:.2f}")
        elif choice == '4':
            save_transactions(transactions)
            print("Data saved. Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

def main():
    """
    Main function to launch the application.
    """
    mode = input("Choose mode: 'gui' for GUI or 'cli' for console: ").strip().lower()
    if mode == 'cli':
        cli_menu()
    else:
        root = tk.Tk()
        app = FinanceTrackerApp(root)
        root.mainloop()

if __name__ == "__main__":
    main()
