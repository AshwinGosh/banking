from database import connect_db
from datetime import datetime

def create_account():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter name: ")
    phone = input("Enter phone number: ")

    try:
        balance = float(input("Enter opening balance: "))
    except:
        print("Invalid balance!")
        conn.close()
        return

    if name == "":
        print("Name cannot be empty!")
        conn.close()
        return

    if balance < 0:
        print("Balance cannot be negative!")
        conn.close()
        return

    cursor.execute("""
    INSERT INTO accounts (name, phone, balance)
    VALUES (?, ?, ?)
    """, (name, phone, balance))

    conn.commit()
    print("Account created successfully!")
    print("Your Account Number is:", cursor.lastrowid)

    conn.close()


def view_accounts():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM accounts")
    accounts = cursor.fetchall()

    if not accounts:
        print("No accounts found.")
        conn.close()
        return

    print("\n--- All Accounts ---")
    print("Acc No | Name | Phone | Balance")
    print("----------------------------------")

    for acc in accounts:
        print(f"{acc[0]} | {acc[1]} | {acc[2]} | {acc[3]}")

    conn.close()


def search_account():
    conn = connect_db()
    cursor = conn.cursor()

    try:
        acc_no = int(input("Enter account number: "))
    except:
        print("Invalid account number!")
        conn.close()
        return

    cursor.execute("SELECT * FROM accounts WHERE account_number = ?", (acc_no,))
    account = cursor.fetchone()

    if account:
        print("\n--- Account Found ---")
        print(f"Account No: {account[0]}")
        print(f"Name: {account[1]}")
        print(f"Phone: {account[2]}")
        print(f"Balance: {account[3]}")
    else:
        print("Account not found.")

    conn.close()


def deposit_money():
    conn = connect_db()
    cursor = conn.cursor()

    try:
        acc_no = int(input("Enter account number: "))
    except:
        print("Invalid account number!")
        conn.close()
        return

    try:
        amount = float(input("Enter deposit amount: "))
    except:
        print("Invalid amount!")
        conn.close()
        return

    if amount <= 0:
        print("Deposit amount must be positive!")
        conn.close()
        return

    cursor.execute("SELECT balance FROM accounts WHERE account_number = ?", (acc_no,))
    account = cursor.fetchone()

    if not account:
        print("Account not found.")
        conn.close()
        return

    new_balance = account[0] + amount

    cursor.execute("""
    UPDATE accounts
    SET balance = ?
    WHERE account_number = ?
    """, (new_balance, acc_no))

    date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO transactions (account_number, type, amount, date_time)
    VALUES (?, ?, ?, ?)
    """, (acc_no, "Deposit", amount, date_time))

    conn.commit()
    print("Money deposited successfully!")
    print("Updated Balance:", new_balance)

    conn.close()
def withdraw_money():
    conn = connect_db()
    cursor = conn.cursor()

    try:
        acc_no = int(input("Enter account number: "))
    except:
        print("Invalid account number!")
        conn.close()
        return

    try:
        amount = float(input("Enter withdrawal amount: "))
    except:
        print("Invalid amount!")
        conn.close()
        return

    if amount <= 0:
        print("Withdrawal amount must be positive!")
        conn.close()
        return

    cursor.execute("SELECT balance FROM accounts WHERE account_number = ?", (acc_no,))
    account = cursor.fetchone()

    if not account:
        print("Account not found.")
        conn.close()
        return

    current_balance = account[0]

    if amount > current_balance:
        print("Insufficient balance!")
        conn.close()
        return

    new_balance = current_balance - amount

    cursor.execute("""
    UPDATE accounts
    SET balance = ?
    WHERE account_number = ?
    """, (new_balance, acc_no))

    date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO transactions (account_number, type, amount, date_time)
    VALUES (?, ?, ?, ?)
    """, (acc_no, "Withdraw", amount, date_time))

    conn.commit()
    print("Withdrawal successful!")
    print("Remaining Balance:", new_balance)

    conn.close()
def check_balance():
    conn = connect_db()
    cursor = conn.cursor()

    try:
        acc_no = int(input("Enter account number: "))
    except:
        print("Invalid account number!")
        conn.close()
        return

    cursor.execute("SELECT balance FROM accounts WHERE account_number = ?", (acc_no,))
    account = cursor.fetchone()

    if account:
        print("\nCurrent Balance:", account[0])
    else:
        print("Account not found.")

    conn.close()
def delete_account():
    conn = connect_db()
    cursor = conn.cursor()

    try:
        acc_no = int(input("Enter account number to delete: "))
    except:
        print("Invalid account number!")
        conn.close()
        return

    cursor.execute("SELECT * FROM accounts WHERE account_number = ?", (acc_no,))
    account = cursor.fetchone()

    if not account:
        print("Account not found.")
        conn.close()
        return

    print("\n--- Account Found ---")
    print(f"Account No: {account[0]}")
    print(f"Name: {account[1]}")
    print(f"Phone: {account[2]}")
    print(f"Balance: {account[3]}")

    confirm = input("Are you sure you want to delete this account? (yes/no): ").lower()

    if confirm != "yes":
        print("Account deletion cancelled.")
        conn.close()
        return

    cursor.execute("DELETE FROM transactions WHERE account_number = ?", (acc_no,))
    cursor.execute("DELETE FROM accounts WHERE account_number = ?", (acc_no,))

    conn.commit()
    print("Account deleted successfully!")

    conn.close()
def view_transactions():
    conn = connect_db()
    cursor = conn.cursor()

    try:
        acc_no = int(input("Enter account number: "))
    except:
        print("Invalid account number!")
        conn.close()
        return

    # check if account exists
    cursor.execute("SELECT * FROM accounts WHERE account_number = ?", (acc_no,))
    account = cursor.fetchone()

    if not account:
        print("Account not found.")
        conn.close()
        return

    # fetch transactions in order (latest first)
    cursor.execute("""
    SELECT type, amount, date_time 
    FROM transactions 
    WHERE account_number = ?
    ORDER BY date_time DESC
    """, (acc_no,))

    transactions = cursor.fetchall()

    if not transactions:
        print("No transactions found.")
        conn.close()
        return

    print("\n--- Transaction History ---")
    print("Type | Amount | Date & Time")
    print("----------------------------------")

    for t in transactions:
        print(f"{t[0]} | {t[1]} | {t[2]}")

    conn.close()