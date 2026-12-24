from getpass import getpass
import database
from security import hash_password
from config import MAX_BALANCE


def display_admin_menu():
    print("----------------------------")
    print("        ADMIN PANEL")
    print("----------------------------")
    print("1. Add Customer")
    print("2. View All Customers")
    print("3. View Customer Details")
    print("4. Logout")


def add_customer():
    account_number = input("Enter Account Number: ").strip()

    if database.get_customer(account_number):
        print("Account number already exists!")
        return False

    name = input("Enter Customer Name: ").strip()
    username = input("Enter Username: ").strip()
    while True:
        password = getpass("Enter Password: ")

        if len(password) >= 7:
            break

        print("Password must contain at least 7 characters!")

    if not account_number or not name or not username:
        print("Fields cannot be empty!")
        return False

    try:
        balance = int(input("Enter Initial Balance: "))
    except ValueError:
        print("Enter a valid number!")
        return False

    if balance < 0 or balance > MAX_BALANCE:
        print("Invalid balance!")
        return False

    password_hash = hash_password(password)

    success = database.create_customer(
        account_number,
        name,
        username,
        password_hash,
        balance
    )

    if success:
        print("Customer added successfully!")
    else:
        print("Account number or username already exists!")

    return success


def display_customer(customer):
    print("----------------------------")
    print("Account Number:", customer["account_number"])
    print("Name:", customer["name"])
    print("Username:", customer["username"])
    print("Balance:", customer["balance"])
    print("----------------------------")


def view_all_customers():
    customers = database.get_all_customers()

    if not customers:
        print("No customers available!")
        return

    for customer in customers:
        display_customer(customer)


def view_customer_details():
    account_number = input("Enter Account Number: ")
    customer = database.get_customer(account_number)

    if customer:
        display_customer(customer)
    else:
        print("Customer not found!")


def admin_panel():
    while True:
        display_admin_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            while True:
                add_customer()

                another = input("Try adding a customer again? (y/n): ")

                if another.lower() != "y":
                    break

        elif choice == "2":
            view_all_customers()

        elif choice == "3":
            view_customer_details()

        elif choice == "4":
            print("Logging out...")
            break

        else:
            print("Invalid choice!")