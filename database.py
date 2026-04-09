import sqlite3

def connect_db():
    conn = sqlite3.connect("bank.db")
    return conn


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS accounts (
        account_number INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT,
        balance REAL DEFAULT 0
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        account_number INTEGER,
        type TEXT,
        amount REAL,
        date_time TEXT,
        FOREIGN KEY (account_number) REFERENCES accounts(account_number)
    )
    """)

    conn.commit()
    conn.close()