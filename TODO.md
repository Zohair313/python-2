# TODO: Professional Refactoring of Personal Finance Tracker

## Step 1: Create FinanceTrackerApp Class in gui.py
- [x] Refactor gui.py to encapsulate GUI logic in a class (FinanceTrackerApp).
- [x] Move global variables (transactions, categories) into the class.
- [x] Initialize GUI components in the class __init__ method.

## Step 2: Improve Error Handling and Validation
- [x] Enhance input validation in add_transaction_gui with more specific messages.
- [x] Add try-except blocks around critical operations (e.g., file I/O, calculations).
- [x] Provide user-friendly error dialogs.

## Step 3: Add Edit and Delete Transaction Features
- [x] Add buttons for Edit and Delete in the GUI.
- [x] Implement edit_transaction method to modify existing transactions.
- [x] Implement delete_transaction method to remove transactions.
- [x] Update treeview selection handling for these actions.

## Step 4: Enhance UI Styling and Layout
- [x] Improve color scheme for better readability (e.g., use a modern theme).
- [x] Add tooltips to buttons and fields.
- [x] Adjust font sizes and spacing for a more polished look.
- [x] Ensure responsive layout.

## Step 5: Integrate and Improve Data Persistence
- [x] Ensure save_transactions and load_transactions are called appropriately.
- [x] Add confirmation before overwriting data or on exit.
- [x] Handle JSON parsing errors gracefully.

## Step 6: Modularize Code
- [ ] Move calculation functions to helpers.py if not already.
- [ ] Add docstrings to all methods and functions.
- [ ] Remove redundant code and improve readability.

## Step 7: Testing and Final Touches
- [x] Run the application and test all features.
- [x] Verify data loading/saving works correctly.
- [x] Check for any bugs and fix them.
- [x] Update README.md if necessary.
