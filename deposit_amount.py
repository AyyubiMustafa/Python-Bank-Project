from data_base import accounts


def deposit(pin):
    print("\n--- DEPOSIT MONEY ---")
    amount = float(input("Enter amount to deposit: "))

    if amount > 0:
        accounts[pin]["balance"] += amount
        accounts[pin]["history"].append(
            f"Deposited: Rs. {amount}"
        )
        print("Money deposited successfully!")
    else:
        print("Invalid amount!")
