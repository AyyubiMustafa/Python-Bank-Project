from data_base import accounts

def withdraw(pin):
    print("\n--- WITHDRAW MONEY ---")
    amount = float(input("Enter amount to withdraw: "))

    if amount <= 0:
        print("Invalid amount!")
    elif amount <= accounts[pin]["balance"]:
        accounts[pin]["balance"] -= amount
        accounts[pin]["history"].append(
            f"Withdrawn: Rs. {amount}"
        )
        print("Please collect your money.")
    else:
        print("Insufficient balance!")
