import sqlite3
DB_NAME = "data/finance.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT NOT NULL,          -- 'income' or 'expense'
        amount REAL NOT NULL,
        category TEXT NOT NULL,
        date TEXT NOT NULL,
        description TEXT
    )
""")
    conn.commit()
    conn.close()

def add_transaction(t_type, amount, category, date, description=None):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO transactions (type, amount, category, date, description) VALUES (?, ?, ?, ?, ?)
        ''', (t_type, amount, category, date, description))
        conn.commit()
        conn.close()

def fetch_transactions():
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM transactions')
        rows = cursor.fetchall()
        conn.close()
        return rows