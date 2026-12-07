class BankAccount :
    def __init__(self, account_holder, account_number, balance = 0.0) :
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount) :
        self.balance += amount
        return self.balance
    def withdraw(self, amount) :
        if amount >= self.balance :
            print("Insufficient Balance")
        else :
            self.balance -= amount
    def display_account_info(self) :
        print("Account Holder :", self.account_holder)
        print("Account Number :", self.account_number)
        print("Balance :", self.balance)
        print("-" * 30)

account1 = BankAccount("MD. Samsul Alam Taki", "2022-1-60-001", 1000.0)
account2 = BankAccount("MD. Maher Al Haque", "2022-1-60-002", 2000.0)
account3 = BankAccount("Sreeporna Bhattacharjoe", "2022-1-60-003", 3000.0)
account1.deposit(500.0)
account2.withdraw(1000.0)
account3.deposit(2000.0)
print("--- Bank Account Information ---")
account1.display_account_info()
account2.display_account_info()
account3.display_account_info()