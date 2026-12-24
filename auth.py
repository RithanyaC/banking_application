import database
from security import verify_password


def admin_login(username, password):
    stored_hash = database.get_admin_hash(username)

    if stored_hash is None:
        return False

    return verify_password(password, stored_hash)


def user_login(account_number, username, password):
    customer = database.get_customer(account_number)

    if customer is None:
        return None

    if customer["username"] != username:
        return None

    if verify_password(password, customer["password_hash"]):
        return customer

    return None