# Personal Finance Tracker

A Python application to track personal finances with a modern GUI interface using Tkinter. Features a split-panel layout for adding transactions, viewing summaries with category breakdowns, and managing a searchable/exportable transactions table.

## Project Description

This Personal Finance Tracker is a desktop application built with Python and Tkinter, designed to help users manage their income and expenses effectively. It offers a user-friendly interface with real-time summaries, category-based spending analysis, and data export capabilities. The app demonstrates proficiency in GUI development, data persistence, and user experience design, making it a strong portfolio piece for showcasing Python skills in practical application development.

## Portfolio Summary

A modern desktop application built with Python (Tkinter) for managing income and expenses. Features date-aware transaction entry with predefined categories, real-time summaries and category breakdowns, sortable & searchable transactions table, CSV export, colorful dark theme, and persistent JSON storage with backward compatibility. Tested for GUI launch, transaction addition, saving, and persistence. Ready for personal use and professional portfolio showcase.

## Features

- Add transactions (income/expense) with date (default today), description, amount, type, and predefined category
- Predefined categories: Food, Transport, Utilities, Savings, Other
- Real-time summary: Total income, expenses, balance with colored labels
- Category spending breakdown for expenses
- Transactions table with columns (Date, Description, Category, Type, Amount), sortable by clicking headers
- Search and filter transactions by description or category
- Export transactions to CSV file
- Dark colorful theme (green for income/add, red for expenses, blue for balance/interactive, orange for clear)
- Persistent data storage in JSON with backward compatibility for old data
- Exception handling for invalid inputs (e.g., negative amounts)
- Auto-save on add transaction
- Edit and delete transactions via GUI buttons
- CLI mode for console-based interaction
- Recursion used in expense calculations

## How to Run

### Prerequisites
- Python 3.x installed
- Tkinter (usually comes with Python)

### Running the Application
Run the main script to launch the GUI:
```bash
python main.py
```

Choose 'gui' for GUI mode or 'cli' for console mode.

The GUI app opens a 900x700 window with:
- Top panel: Input form for new transactions (Description, Category, Amount, Type dropdown, Date, Add button)
- Middle: Transactions table with scrollbar
- Bottom: Summary totals and action buttons (Save, Load, Edit, Delete)

Add a transaction, view updates, edit/delete selected, or save/load data.

**Note**: Sample data in data.json includes realistic transactions for demo. Edit or delete them to start fresh.

## Project Structure

- `main.py`: Entry point to launch GUI or CLI
- `gui.py`: Tkinter GUI with layout, functions, and styling
- `helpers.py`: Data management (add/load/save transactions, calculations)
- `data.json`: Stores transactions persistently
- `README.md`: This file
- `TODO.md`: Implementation steps (completed)

## Concepts Applied

- Variables, Data Types, Input/Output
- Operators, If-Else, Loops, Break/Continue, match-case (Switch)
- Functions, Recursion, Variable Scope
- Lists (Arrays), 2D Lists, Dictionaries
- Strings, Exception Handling
- GUI using Tkinter and ttk (Frames, Treeview, Combobox, Styles, Tooltips)
- File I/O with JSON and CSV export

## Future Enhancements

- Add a demo dataset (sample transactions) for quick exploration.
- Include UI screenshots in README for visual reference.
- Upgrade to SQLite database for better scalability and querying.
- Implement data visualization (charts for spending trends).
- Support custom categories beyond predefined list.

## AI Usage

AI was used to generate initial code structure, implement functions, and ensure best practices in Python development.
