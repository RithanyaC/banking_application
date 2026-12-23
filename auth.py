from config import ADMIN_USERNAME, ADMIN_PASSWORD


def admin_login(username, password):
    return (
        username == ADMIN_USERNAME
        and password == ADMIN_PASSWORD
    )


def user_login(customers, account_number, username, password):
    customer = customers.get(account_number)

    if customer is None:
        return None

    if username == customer["username"] and password == customer["password"]:
        return customer

    return None