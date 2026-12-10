from data_base import accounts
from menu import menu


def login():
    print("\n--- LOGIN ---")
    pin = input("Enter your PIN: ")

    if pin in accounts:
        print("Login successful!")
        menu(pin)
    else:
        print("Invalid PIN!")