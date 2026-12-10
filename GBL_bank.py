
from account_create import create
from login_account import login


def main():
    while True:
        print("\n===== WELCOME TO MY BANK =====")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create()

        elif choice == "2":
            login()

        elif choice == "3":
            print("Thank you for using our bank!")
            break

        else:
            print("Invalid choice! Try again.")


main()
