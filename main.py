from getpass import getpass
from config import ADMIN_USERNAME
import database

from security import hash_password
from auth import admin_login, user_login
from admin import admin_panel
from user import user_panel


def setup_admin():
    if database.get_admin_hash(ADMIN_USERNAME) is not None:
        return

    print("First-time admin setup")

    while True:
        password = getpass("Create Admin Password: ")
        confirm = getpass("Confirm Admin Password: ")

        if len(password) < 7:
            print("Password must contain at least 7 characters!")

        elif password != confirm:
            print("Passwords do not match!")

        else:
            database.create_admin(
                ADMIN_USERNAME,
                hash_password(password)
            )

            print("Admin account created successfully!")
            break


def display_main_menu():
    print("----------------------------")
    print("   BANK MANAGEMENT SYSTEM")
    print("----------------------------")
    print("1. Admin Login")
    print("2. User Login")
    print("3. Exit")


def main():
    database.initialize_database()
    setup_admin()

    while True:
        display_main_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            username = input("Enter Admin Username: ")
            password = getpass("Enter Admin Password: ")

            if admin_login(username, password):
                print("Welcome Admin!")
                admin_panel()
            else:
                print("Invalid Credentials!")

        elif choice == "2":
            account_number = input("Enter Account Number: ")
            username = input("Enter Username: ")
            password = getpass("Enter Password: ")

            customer = user_login(
                account_number, username, password
            )

            if customer is not None:
                print("Welcome", customer["name"])
                user_panel(account_number)
            else:
                print("Invalid Credentials!")

        elif choice == "3":
            print("Thank you for visiting!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()