import database
from config import MAX_BALANCE


def check_balance(account_number):
    customer = database.get_customer(account_number)
    return customer["balance"]


def deposit(account_number, amount):
    if amount <= 0 or amount > MAX_BALANCE:
        return "invalid_amount"

    if database.change_balance(account_number, amount):
        return "success"

    return "balance_limit"


def withdraw(account_number, amount):
    if amount <= 0 or amount > MAX_BALANCE:
        return "invalid_amount"

    if database.change_balance(account_number, -amount):
        return "success"

    return "insufficient_balance"