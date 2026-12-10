from data_base import accounts


def bankstatement(pin):
    print("\n--- BANK STATEMENT ---")
    print("Account Holder:", accounts[pin]["name"])

    if len(accounts[pin]["history"]) == 0:
        print("No transactions yet.")
    else:
        for transaction in accounts[pin]["history"]:
            print(transaction)

    print("Current Balance: Rs.", accounts[pin]["balance"])
