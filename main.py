
admin_username = "admin"
admin_password = "admin123"
customers = {}

while True:
    print("--------------------------------")
    print("     BANK MANAGEMENT SYSTEM")
    print("--------------------------------")
    print("1. Admin Login")
    print("2. User Login")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        username = input("Enter Admin Username: ")
        password = input("Enter Admin Password: ")

        if username == admin_username and password == admin_password:
            print("Welcome Admin!")

            while True:
                print("--------------------------------")
                print("     ADMIN PANEL")
                print("--------------------------------")
                print("1. Add Customer")
                print("2. View All Customers")
                print("3. View Customer Details")
                print("4. Logout")
                admin_choice = input("Enter your choice: ")

                if admin_choice == "1":
                    while True:
                        account_number = input("Enter Account Number: ")

                        if account_number in customers:
                            print("Account number already exists!")
                            continue

                        name = input("Enter Customer Name: ")
                        customer_username = input("Enter Username: ")
                        customer_password = input("Enter Password: ")
                        balance = int(input("Enter Initial Balance: "))

                        if balance < 0:
                            print("Invalid balance!")
                            continue

                        customers[account_number] = {
                            "name": name,
                            "username": customer_username,
                            "password": customer_password,
                            "balance": balance
                        }

                        print("Customer added successfully!")
                        break


                elif admin_choice == "2":
                    if not customers:
                        print("No customers available!")
                    else:
                        for account, details in customers.items():
                            print("--------------------------------")
                            print("Account Number:", account)
                            print("Name:", details["name"])
                            print("Username:", details["username"])
                            print("Balance:", details["balance"])

                elif admin_choice == "3":
                    account_number = input("Enter Account Number: ")

                    if account_number in customers:
                        details = customers[account_number]

                        print("Account Number:", account_number)
                        print("Name:", details["name"])
                        print("Username:", details["username"])
                        print("Balance:", details["balance"])
                    else:
                        print("Customer not found!")

                elif admin_choice == "4":
                    print("Logging out")
                    break

                else:
                    print("Invalid choice")

        else:
            print("Invalid Credentials")

    elif choice == "2":
        account_number = input("Enter Account Number: ")
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if account_number in customers:
            customer = customers[account_number]

            if username == customer["username"] and password == customer["password"]:
                print("Welcome", customer["name"])

                while True:
                    print("--------------------------------")
                    print("     USER PANEL")
                    print("--------------------------------")
                    print("1. Check Balance")
                    print("2. Deposit Money")
                    print("3. Withdraw Money")
                    print("4. Logout")
                    user_choice = input("Enter your choice: ")

                    if user_choice == "1":
                        print("Available Balance:", customer["balance"])

                  
                    elif user_choice == "2":
                        amount = int(input("Enter Deposit Amount: "))

                        if amount > 0:
                            customer["balance"] += amount
                            print("Deposit successful!")
                            print("Updated Balance:", customer["balance"])
                        else:
                            print("Invalid amount!")

  
                    elif user_choice == "3":
                        amount = int(input("Enter Withdrawal Amount: "))

                        if amount <= 0:
                            print("Invalid amount!")
                        elif amount > customer["balance"]:
                            print("Insufficient balance!")
                        else:
                            customer["balance"] -= amount
                            print("Withdrawal successful!")
                            print("Updated Balance:", customer["balance"])

                    elif user_choice == "4":
                        print("Logging out")
                        break

                    else:
                        print("Invalid choice")

            else:
                print("Invalid Credentials")

        else:
            print("Account not found!")


    elif choice == "3":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice")
