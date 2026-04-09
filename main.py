from database import create_tables
from account import create_account, view_accounts, search_account, deposit_money, withdraw_money,check_balance,delete_account,view_transactions

create_tables()

while True:
    print("\n--- Banking System ---")
    print("1. Create Account")
    print("2. View All Accounts")
    print("3. Search Account")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Check Balance")
    print("7. Delete Account")
    print("8. Transaction History")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        view_accounts()

    elif choice == "3":
        search_account()

    elif choice == "4":
        deposit_money()

    elif choice == "5":
        withdraw_money()

    elif choice == "6":
        check_balance()

    elif choice == "7":
        delete_account()

    elif choice == "8":
       view_transactions()

    elif choice == "9":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")