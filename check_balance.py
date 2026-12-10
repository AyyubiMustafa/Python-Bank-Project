from data_base import accounts

def balance(pin):
    print("\n--- ACCOUNT BALANCE ---")
    print("Name:", accounts[pin]["name"])
    print("Available Balance: Rs.", accounts[pin]["balance"])