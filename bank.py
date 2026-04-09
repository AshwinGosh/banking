import sqlite3
conn = sqlite3.connect('bank.db')
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_number TEXT PRIMARY KEY,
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
    date TEXT,
    FOREIGN KEY (account_number) REFERENCES accounts (account_number)
)
""")

conn.commit()
conn.close()
print("Tables created successfully.")
               