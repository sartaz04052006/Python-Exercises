balance = 20000

while True:
    print("\n--- ATM Menu ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    
    try:
        choice = int(input("Enter your choice (1-4): "))
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 4.")
        continue
        
    if choice == 1:
        print(f"Your current balance is: Tk. {balance}")
    elif choice == 2:
        try:
            amount = float(input("Enter deposit amount: Tk. "))
            if amount > 0:
                balance += amount
                print(f"Successfully deposited Tk. {amount:.2f}. New balance: Tk. {balance:.2f}")
            else:
                print("Deposit amount must be positive.")
        except ValueError:
            print("Invalid input. Please enter a numerical value.")
    elif choice == 3:
        try:
            amount = float(input("Enter withdrawal amount: Tk. "))
            if amount > 0:
                if amount <= balance:
                    balance -= amount
                    print(f"Successfully withdrew Tk. {amount:.2f}. Remaining balance: Tk. {balance:.2f}")
                else:
                    print("Insufficient balance for this withdrawal.")
            else:
                print("Withdrawal amount must be positive.")
        except ValueError:
            print("Invalid input. Please enter a numerical value.")
    elif choice == 4:
        print("Thank you for using our ATM. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid menu option (1-4).")
