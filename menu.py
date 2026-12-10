from deposit_amount import deposit
from withdraw_amount import withdraw
from check_balance import balance
from bank_statement import bankstatement



def menu(pin):
    while True:
        print("\n===== BANK MENU =====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Balance")
        print("4. Bank Statement")
        print("5. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            deposit(pin)

        elif choice == "2":
            withdraw(pin)

        elif choice == "3":
            balance(pin)

        elif choice == "4":
            bankstatement(pin)

        elif choice == "5":
            print("Logout successful!")
            break

        else:
            print("Invalid choice! Try again.")

