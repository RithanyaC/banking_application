def display_admin_menu():
    print("--------------------------------")
    print("        ADMIN PANEL")
    print("--------------------------------")
    print("1. Add Customer")
    print("2. View All Customers")
    print("3. View Customer Details")
    print("4. Logout")


def add_customer(customers):
    account_number = input("Enter Account Number: ")

    if account_number in customers:
        print("Account number already exists!")
        return False

    name = input("Enter Customer Name: ")
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    balance = int(input("Enter Initial Balance: "))

    if balance < 0:
        print("Invalid balance!")
        return False

    customers[account_number] = {
        "name": name,
        "username": username,
        "password": password,
        "balance": balance
    }

    print("Customer added successfully!")
    return True


def display_customer(account_number, details):
    print("--------------------------------")
    print("Account Number:", account_number)
    print("Name:", details["name"])
    print("Username:", details["username"])
    print("Balance:", details["balance"])
    print("--------------------------------")


def view_all_customers(customers):
    if not customers:
        print("No customers available!")
        return

    for account, details in customers.items():
        display_customer(account, details)


def view_customer_details(customers):
    account_number = input("Enter Account Number: ")

    if account_number in customers:
        display_customer(account_number, customers[account_number])
    else:
        print("Customer not found!")


def admin_panel(customers):
    while True:
        display_admin_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            while True:
                success = add_customer(customers)

                if not success:
                    continue

                another = input("Add another customer? (y/n): ")

                if another.lower() != "y":
                    break

        elif choice == "2":
            view_all_customers(customers)

        elif choice == "3":
            view_customer_details(customers)

        elif choice == "4":
            print("Logging out")
            break

        else:
            print("Invalid choice")