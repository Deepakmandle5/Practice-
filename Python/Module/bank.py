import bank

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Balance:", bank.check_balance())

    elif choice == 2:
        amount = int(input("Enter amount: "))
        print(bank.deposit(amount))

    elif choice == 3:
        amount = int(input("Enter amount: "))
        print(bank.withdraw(amount))

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
