import sqlite3

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    amount REAL NOT NULL
)
""")
conn.commit()
conn.close()


def add_expense(name, amount):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO expenses (name,amount) VALUES (?,?)",(name,amount))
   
    conn.commit();
    conn.close()

def show_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    conn.row_factory = sqlite3.Row
    cursor.execute("SELECT * FROM expenses")
    data=cursor.fetchall()
    print(data)
    conn.commit()
    conn.close()
    return data


def update_expense(expense_id, new_name, new_amount):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE  expenses SET name=?, amount=? WHERE id=?",(new_name,new_amount,expense_id))
    conn.commit()
    conn.close()
    


def delete_expense1(expense_id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id=?",(expense_id,))
    print(cursor.rowcount)
    conn.commit()
    conn.close()
    return cursor.rowcount


def delete_expense():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses")
    conn.commit()
    conn.close()
    return cursor.rowcount

def searchexpenses(name):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id , name , amount FROM expenses WHERE name LIKE ?",(f"%{name}%",))
    data=cursor.fetchall()
    print(data)
    conn.commit()
    conn.close()
    return data

def calulateexpense():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) FROM expenses")
    
    conn.commit()
    return cursor.fetchone()[0] or 0

show_expenses()
delete_expense1(63)
