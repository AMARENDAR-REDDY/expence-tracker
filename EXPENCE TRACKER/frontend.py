import tkinter as tk
from tkinter import ttk, messagebox
import backend  # Import the backend functions

# Function to add an expense
def handle_add_expense():
    date = date_entry.get()
    category = category_entry.get()
    amount = amount_entry.get()
    description = desc_entry.get()

    if not (date and category and amount):
        messagebox.showerror("Error", "Please fill in Date, Category, and Amount")
        return

    message = backend.add_expense(date, category, amount, description)
    messagebox.showinfo("Result", message)
    fetch_and_display_expenses()

# Function to fetch and display expenses
def fetch_and_display_expenses():
    for row in expense_table.get_children():
        expense_table.delete(row)

    expenses = backend.fetch_expenses()
    for row in expenses:
        expense_table.insert("", "end", values=row)

# Function to edit an expense
def handle_edit_expense():
    selected = expense_table.focus()
    if not selected:
        messagebox.showerror("Error", "Please select an expense to edit")
        return

    values = expense_table.item(selected, "values")
    expense_id = values[0]

    new_date = date_entry.get()
    new_category = category_entry.get()
    new_amount = amount_entry.get()
    new_desc = desc_entry.get()

    message = backend.edit_expense(expense_id, new_date, new_category, new_amount, new_desc)
    messagebox.showinfo("Result", message)
    fetch_and_display_expenses()

# Function to delete an expense
def handle_delete_expense():
    selected = expense_table.focus()
    if not selected:
        messagebox.showerror("Error", "Please select an expense to delete")
        return

    values = expense_table.item(selected, "values")
    expense_id = values[0]

    message = backend.delete_expense(expense_id)
    messagebox.showinfo("Result", message)
    fetch_and_display_expenses()

# Function to show the expense chart
def handle_show_chart():
    backend.show_chart()

# GUI Setup
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("700x500")

# Input Fields
tk.Label(root, text="Date (YYYY-MM-DD):").grid(row=0, column=0, padx=5, pady=5)
date_entry = tk.Entry(root)
date_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Category:").grid(row=1, column=0, padx=5, pady=5)
category_entry = tk.Entry(root)
category_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(root, text="Amount:").grid(row=2, column=0, padx=5, pady=5)
amount_entry = tk.Entry(root)
amount_entry.grid(row=2, column=1, padx=5, pady=5)

tk.Label(root, text="Description:").grid(row=3, column=0, padx=5, pady=5)
desc_entry = tk.Entry(root)
desc_entry.grid(row=3, column=1, padx=5, pady=5)

# Buttons
tk.Button(root, text="Add Expense", command=handle_add_expense).grid(row=4, column=0, columnspan=2, pady=10)
tk.Button(root, text="Edit Expense", command=handle_edit_expense).grid(row=5, column=0, columnspan=2, pady=10)
tk.Button(root, text="Delete Expense", command=handle_delete_expense).grid(row=6, column=0, columnspan=2, pady=10)
tk.Button(root, text="Show Chart", command=handle_show_chart).grid(row=7, column=0, columnspan=2, pady=10)

# Expense Table
expense_table = ttk.Treeview(root, columns=("ID", "Date", "Category", "Amount", "Description"), show="headings")
expense_table.heading("ID", text="ID")
expense_table.heading("Date", text="Date")
expense_table.heading("Category", text="Category")
expense_table.heading("Amount", text="Amount")
expense_table.heading("Description", text="Description")
expense_table.grid(row=9, column=0, columnspan=2, pady=10)

# Load Data
fetch_and_display_expenses()

root.mainloop()
