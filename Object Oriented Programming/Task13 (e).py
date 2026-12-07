class Wallet:
    def __init__(self, initial_balance=0.0):
        # Store the wallet balance as a private attribute
        self.__balance = float(initial_balance)

    def add_money(self, amount):
        """Method to add money to the wallet."""
        if amount > 0:
            self.__balance += amount
            print(f"Successfully added ${amount:.2f} to your wallet.")
        else:
            print("Amount to add must be positive.")

    def spend_money(self, amount):
        """Method to spend money from the wallet."""
        if amount <= 0:
            print("Amount to spend must be positive.")
        elif amount > self.__balance:
            print(f"Insufficient funds. Current balance is ${self.__balance:.2f}.")
        else:
            self.__balance -= amount
            print(f"Successfully spent ${amount:.2f}.")

    def display_balance(self):
        """Method to display the current balance."""
        print(f"Current Wallet Balance: ${self.__balance:.2f}")

# Quick demonstration of the Wallet class
my_wallet = Wallet(50.0)
my_wallet.display_balance()
my_wallet.add_money(25.50)
my_wallet.display_balance()
my_wallet.spend_money(40.0)
my_wallet.display_balance()
my_wallet.spend_money(100.0)  # Should show insufficient funds