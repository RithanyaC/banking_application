from transactions import check_balance, deposit, withdraw


def display_user_menu():
    print("--------------------------------")
    print("        USER PANEL")
    print("--------------------------------")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Logout")


def user_panel(customer):
    while True:
        display_user_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Available Balance:", check_balance(customer))

        elif choice == "2":
            amount = int(input("Enter Deposit Amount: "))

            if deposit(customer, amount):
                print("Deposit successful!")
                print("Updated Balance:", check_balance(customer))
            else:
                print("Invalid amount!")

        elif choice == "3":
            amount = int(input("Enter Withdrawal Amount: "))
            result = withdraw(customer, amount)

            if result == "success":
                print("Withdrawal successful!")
                print("Updated Balance:", check_balance(customer))

            elif result == "invalid_amount":
                print("Invalid amount!")

            elif result == "insufficient_balance":
                print("Insufficient balance!")

        elif choice == "4":
            print("Logging out")
            break

        else:
            print("Invalid choice")