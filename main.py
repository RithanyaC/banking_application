from database import customers
from auth import admin_login, user_login
from admin import admin_panel
from user import user_panel

def display_main_menu():
    print("--------------------------------")
    print("     BANK MANAGEMENT SYSTEM")
    print("--------------------------------")
    print("1. Admin Login")
    print("2. User Login")
    print("3. Exit")


def main():
    while True:
        display_main_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            username = input("Enter Admin Username: ")
            password = input("Enter Admin Password: ")

            if admin_login(username, password):
                print("Welcome Admin!")
                admin_panel(customers)
            else:
                print("Invalid Credentials")

        elif choice == "2":
            account_number = input("Enter Account Number: ")
            username = input("Enter Username: ")
            password = input("Enter Password: ")

            customer = user_login(
                customers, account_number, username, password
            )

            if customer is not None:
                print("Welcome", customer["name"])
                user_panel(customer)
            else:
                print("Invalid Credentials")

        elif choice == "3":
            print("Thank you for visiting!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()