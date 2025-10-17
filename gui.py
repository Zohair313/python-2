# gui.py - GUI for Personal Finance Tracker

import tkinter as tk
from tkinter import ttk, messagebox
from helpers import add_transaction, display_transactions, calculate_summary, save_transactions, load_transactions
import datetime

class Tooltip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tooltip = None
        widget.bind("<Enter>", self.show_tooltip)
        widget.bind("<Leave>", self.hide_tooltip)

    def show_tooltip(self, event=None):
        x, y, _, _ = self.widget.bbox("insert")
        x += self.widget.winfo_rootx() + 25
        y += self.widget.winfo_rooty() + 25
        self.tooltip = tk.Toplevel(self.widget)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.wm_geometry(f"+{x}+{y}")
        label = tk.Label(self.tooltip, text=self.text, background="yellow", relief="solid", borderwidth=1)
        label.pack()

    def hide_tooltip(self, event=None):
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None

class FinanceTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Finance Tracker")
        self.root.geometry("900x700")
        self.root.configure(bg="#e6f7ff")  # Light blue background

        # Set style
        style = ttk.Style()
        style.theme_use('alt')  # Colorful theme
        style.configure("TFrame", background="#e6f7ff")  # Light blue background
        style.configure("TLabelFrame", background="#cceeff", borderwidth=2, relief="groove")
        style.configure("TLabelFrame.Label", background="#cceeff", font=("Arial", 12, "bold"), foreground="#003366")
        style.configure("TLabel", background="#e6f7ff", font=("Arial", 10))
        style.configure("TEntry", font=("Arial", 10))
        style.configure("TCombobox", font=("Arial", 10))
        style.configure("TButton", font=("Arial", 10, "bold"))
        style.configure("Add.TButton", background="#4CAF50", foreground="white")
        style.map("Add.TButton", background=[("active", "#45a049")])
        style.configure("Delete.TButton", background="#f44336", foreground="white")
        style.map("Delete.TButton", background=[("active", "#d32f2f")])
        style.configure("Edit.TButton", background="#ff9800", foreground="white")
        style.map("Edit.TButton", background=[("active", "#f57c00")])
        style.configure("Save.TButton", background="#2196F3", foreground="white")
        style.map("Save.TButton", background=[("active", "#1976D2")])
        style.configure("Load.TButton", background="#9c27b0", foreground="white")
        style.map("Load.TButton", background=[("active", "#7b1fa2")])
        style.configure("Treeview", font=("Arial", 9), rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"), background="#ffcc00", foreground="#000000")
        style.configure("evenrow", background="#f0f8ff")
        style.configure("oddrow", background="#ffffff")

        # Load transactions from file
        self.transactions = load_transactions()

        # Create main frame
        self.main_frame = ttk.Frame(self.root, padding="15")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.rowconfigure(1, weight=1)

        # Input frame
        self.input_frame = ttk.LabelFrame(self.main_frame, text="Add Transaction", padding="10")
        self.input_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        # Description
        ttk.Label(self.input_frame, text="Description:").grid(row=0, column=0, sticky=tk.W)
        self.desc_entry = ttk.Entry(self.input_frame, width=30)
        self.desc_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 0))

        # Category
        ttk.Label(self.input_frame, text="Category:").grid(row=1, column=0, sticky=tk.W)
        self.cat_entry = ttk.Entry(self.input_frame, width=30)
        self.cat_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 0))

        # Amount
        ttk.Label(self.input_frame, text="Amount:").grid(row=2, column=0, sticky=tk.W)
        self.amount_entry = ttk.Entry(self.input_frame, width=30)
        self.amount_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(5, 0))

        # Type
        ttk.Label(self.input_frame, text="Type:").grid(row=3, column=0, sticky=tk.W)
        self.type_var = tk.StringVar()
        self.type_combo = ttk.Combobox(self.input_frame, textvariable=self.type_var, values=["income", "expense"], state="readonly")
        self.type_combo.grid(row=3, column=1, sticky=(tk.W, tk.E), padx=(5, 0))
        self.type_combo.current(0)

        # Date
        ttk.Label(self.input_frame, text="Date (YYYY-MM-DD):").grid(row=4, column=0, sticky=tk.W)
        self.date_entry = ttk.Entry(self.input_frame, width=30)
        self.date_entry.insert(0, datetime.datetime.today().strftime('%Y-%m-%d'))
        self.date_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), padx=(5, 0))

        # Add button
        self.add_btn = ttk.Button(self.input_frame, text="Add Transaction", command=self.add_transaction_gui, style="Add.TButton")
        self.add_btn.grid(row=5, column=0, columnspan=2, pady=(10, 0))
        Tooltip(self.add_btn, "Add a new transaction to the list")

        # Display frame
        self.display_frame = ttk.LabelFrame(self.main_frame, text="Transactions", padding="10")
        self.display_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Treeview for transactions
        columns = ("Description", "Category", "Amount", "Type", "Date")
        self.tree = ttk.Treeview(self.display_frame, columns=columns, show="headings", height=10)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Scrollbar
        scrollbar = ttk.Scrollbar(self.display_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        # Summary frame
        self.summary_frame = ttk.LabelFrame(self.main_frame, text="Summary", padding="10")
        self.summary_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(10, 0))

        self.total_income_label = ttk.Label(self.summary_frame, text="Total Income: $0.00")
        self.total_income_label.grid(row=0, column=0, sticky=tk.W)

        self.total_expense_label = ttk.Label(self.summary_frame, text="Total Expense: $0.00")
        self.total_expense_label.grid(row=1, column=0, sticky=tk.W)

        self.balance_label = ttk.Label(self.summary_frame, text="Balance: $0.00")
        self.balance_label.grid(row=2, column=0, sticky=tk.W)

        # Save button
        self.save_btn = ttk.Button(self.summary_frame, text="Save Data", command=self.save_data, style="Save.TButton")
        self.save_btn.grid(row=0, column=1, padx=(10, 0))
        Tooltip(self.save_btn, "Save transactions to file")

        # Load button
        self.load_btn = ttk.Button(self.summary_frame, text="Load Data", command=self.load_data, style="Load.TButton")
        self.load_btn.grid(row=1, column=1, padx=(10, 0))
        Tooltip(self.load_btn, "Load transactions from file")

        # Edit button
        self.edit_btn = ttk.Button(self.summary_frame, text="Edit Selected", command=self.edit_transaction_gui, style="Edit.TButton")
        self.edit_btn.grid(row=2, column=1, padx=(10, 0))
        Tooltip(self.edit_btn, "Edit the selected transaction")

        # Delete button
        self.delete_btn = ttk.Button(self.summary_frame, text="Delete Selected", command=self.delete_transaction_gui, style="Delete.TButton")
        self.delete_btn.grid(row=3, column=1, padx=(10, 0))
        Tooltip(self.delete_btn, "Delete the selected transaction")

        # Initial display
        self.display_transactions_gui()
        self.calculate_summary_gui()

        # Bind close event to save
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def add_transaction_gui(self):
        desc = self.desc_entry.get()
        cat = self.cat_entry.get()
        amount = self.amount_entry.get()
        ttype = self.type_var.get()
        date = self.date_entry.get()

        if not desc or not cat or not amount or not ttype:
            messagebox.showerror("Error", "All fields are required.")
            return

        try:
            self.transactions = add_transaction(self.transactions, desc, cat, amount, ttype, date)
            self.display_transactions_gui()
            self.calculate_summary_gui()
            # Clear entries
            self.desc_entry.delete(0, tk.END)
            self.cat_entry.delete(0, tk.END)
            self.amount_entry.delete(0, tk.END)
            self.date_entry.delete(0, tk.END)
            self.type_combo.current(0)
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def display_transactions_gui(self):
        # Clear tree
        for item in self.tree.get_children():
            self.tree.delete(item)
        # Populate with alternating row colors
        for i, txn in enumerate(self.transactions):
            tags = ("evenrow",) if i % 2 == 0 else ("oddrow",)
            self.tree.insert("", tk.END, values=(txn['description'], txn['category'], f"{txn['amount']:.2f}", txn['type'], txn['date']), tags=tags)

    def calculate_summary_gui(self):
        total_income, total_expense, balance = calculate_summary(self.transactions)
        self.total_income_label.config(text=f"Total Income: ${total_income:.2f}")
        self.total_expense_label.config(text=f"Total Expense: ${total_expense:.2f}")
        self.balance_label.config(text=f"Balance: ${balance:.2f}")

    def save_data(self):
        save_transactions(self.transactions)
        messagebox.showinfo("Success", "Data saved successfully!")

    def load_data(self):
        self.transactions = load_transactions()
        self.display_transactions_gui()
        self.calculate_summary_gui()
        messagebox.showinfo("Success", "Data loaded successfully!")

    def edit_transaction_gui(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a transaction to edit.")
            return
        item = self.tree.item(selected_item)
        values = item['values']
        # Populate fields with selected transaction
        self.desc_entry.delete(0, tk.END)
        self.desc_entry.insert(0, values[0])
        self.cat_entry.delete(0, tk.END)
        self.cat_entry.insert(0, values[1])
        self.amount_entry.delete(0, tk.END)
        self.amount_entry.insert(0, values[2])
        self.type_var.set(values[3])
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, values[4])
        # Remove old transaction
        index = self.tree.index(selected_item)
        del self.transactions[index]
        self.display_transactions_gui()
        self.calculate_summary_gui()

    def delete_transaction_gui(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a transaction to delete.")
            return
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this transaction?"):
            index = self.tree.index(selected_item)
            del self.transactions[index]
            self.display_transactions_gui()
            self.calculate_summary_gui()
            self.save_data()

    def on_close(self):
        self.save_data()
        self.root.destroy()
