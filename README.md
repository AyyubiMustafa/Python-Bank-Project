# GBL Bank — Mini Python Bank Project

A simple console-based bank system written in Python. Create an account with a PIN, log in, and manage your money — deposit, withdraw, check your balance, and view a bank statement.

## Features

- Create an account (name + PIN)
- Login with PIN
- Deposit money
- Withdraw money (with insufficient-balance check)
- Check balance
- Bank statement with transaction history
- Logout / exit

## Project structure

| File | What it does |
| --- | --- |
| `GBL_bank.py` | Entry point — main menu (Create Account / Login / Exit) |
| `account_create.py` | Creates a new account |
| `login_account.py` | Logs in with a PIN |
| `menu.py` | Bank menu after login |
| `data_base.py` | In-memory store for all accounts |
| `deposit_amount.py` | Deposits money |
| `withdraw_amount.py` | Withdraws money |
| `check_balance.py` | Shows the account balance |
| `bank_statement.py` | Shows the transaction history |

## How to run

```bash
python GBL_bank.py
```

Requires Python 3. No extra packages needed.

## Note

Accounts are stored in memory only (`data_base.py`), so they are cleared when the program closes.
