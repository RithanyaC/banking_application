def check_balance(customer):
    return customer["balance"]


def deposit(customer, amount):
    if amount <= 0:
        return False

    customer["balance"] += amount
    return True


def withdraw(customer, amount):
    if amount <= 0:
        return "invalid_amount"

    if amount > customer["balance"]:
        return "insufficient_balance"

    customer["balance"] -= amount
    return "success"