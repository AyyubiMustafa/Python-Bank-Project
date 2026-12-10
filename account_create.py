from data_base import accounts


def create():
    print("\n--- CREATE ACCOUNT ---")
    name = input("Enter your name: ")
    pin = input("Create your PIN: ")
    
    if pin in accounts:
        print("Account already exists!")
    else:
        accounts[pin] = {
            "name": name,
            "balance": 0,
            "history": []
        }
        print("Account created successfully!")