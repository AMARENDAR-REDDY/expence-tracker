import mysql.connector # type: ignore
import matplotlib.pyplot as plt # type: ignore

# Connect to MySQL database
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # Change to your MySQL username
        password="Amar@9391",  # Change to your MySQL password
        database="tracker"
    )

# Insert a new expense
def add_expense(date, category, amount, description):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO expenses (date, category, amount, description) VALUES (%s, %s, %s, %s)",
                       (date, category, amount, description))
        conn.commit()
        conn.close()
    except Exception as e:
        return str(e)
    return "Expense added successfully!"

# Fetch expenses (with sorting)
def fetch_expenses(category_filter=None, sort_by="date"):
    conn = connect_db()
    cursor = conn.cursor()
    query = "SELECT id, date, category, amount, description FROM expenses"

    if category_filter:
        query += " WHERE category = %s ORDER BY " + sort_by
        cursor.execute(query, (category_filter,))
    else:
        query += " ORDER BY " + sort_by
        cursor.execute(query)

    results = cursor.fetchall()
    conn.close()
    return results

# Edit an expense
def edit_expense(expense_id, date, category, amount, description):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE expenses SET date=%s, category=%s, amount=%s, description=%s WHERE id=%s",
                       (date, category, amount, description, expense_id))
        conn.commit()
        conn.close()
    except Exception as e:
        return str(e)
    return "Expense updated successfully!"

# Delete an expense
def delete_expense(expense_id):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM expenses WHERE id=%s", (expense_id,))
        conn.commit()
        conn.close()
    except Exception as e:
        return str(e)
    return "Expense deleted successfully!"

# Show expense chart
def show_chart():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")

    categories = []
    amounts = []
    for row in cursor.fetchall():
        categories.append(row[0])
        amounts.append(row[1])

    conn.close()

    plt.figure(figsize=(6, 6))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)
    plt.title("Expense Distribution by Category")
    plt.show()
