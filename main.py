from fastapi import FastAPI
import sqlite3

app = FastAPI(title="My Expense Tracker API")

def get_db():
    conn = sqlite3.connect("expense.db")
    conn.row_factory = sqlite3.Row
    return conn

# Table banao
conn = get_db()
conn.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    amount REAL,
    category TEXT
)
""")
conn.commit()
conn.close()

@app.get("/")
def home():
    return {"message": "Expense Tracker Chal Gaya"}

@app.post("/expenses")
def add_expense(title: str, amount: float, category: str):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO expenses (title, amount, category) VALUES (?, ?, ?)", (title, amount, category))
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return {"id": new_id, "title": title, "amount": amount, "category": category}

@app.get("/expenses")
def get_all_expenses():
    conn = get_db()
    rows = conn.execute("SELECT * FROM expenses").fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.get("/total")
def get_total():
    conn = get_db()
    row = conn.execute("SELECT SUM(amount) as total FROM expenses").fetchone()
    conn.close()
    total = row["total"] if row["total"] else 0
    return {"total_kharcha": total}

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    if deleted == 0:
        return {"message": "Ye id wala kharcha nahi mila"}
    return {"message": "Kharcha delete ho gaya", "id": expense_id}