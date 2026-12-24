from transactions import check_balance, deposit, withdraw


def display_user_menu():
    print("----------------------------")
    print("         USER PANEL")
    print("----------------------------")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Logout")


def user_panel(account_number):
    while True:
        display_user_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Available Balance:", check_balance(account_number))

        elif choice == "2":
            try:
                amount = int(input("Enter Deposit Amount: "))
            except ValueError:
                print("Enter a valid number!")
                continue

            result = deposit(account_number, amount)

            if result == "success":
                print("Deposit successful!")
                print("Updated Balance:", check_balance(account_number))

            elif result == "balance_limit":
                print("Balance limit exceeded!")

            else:
                print("Invalid amount!")

        elif choice == "3":
            try:
                amount = int(input("Enter Withdrawal Amount: "))
            except ValueError:
                print("Enter a valid number!")
                continue

            result = withdraw(account_number, amount)

            if result == "success":
                print("Withdrawal successful!")
                print("Updated Balance:", check_balance(account_number))

            elif result == "insufficient_balance":
                print("Insufficient balance!")

            else:
                print("Invalid amount!")

        elif choice == "4":
            print("Logging out...")
            break

        else:
            print("Invalid choice!")