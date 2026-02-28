class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposit: +${amount:.2f}")
            print(f"✓ Deposited ${amount:.2f}")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        elif amount > 0:
            self.balance -= amount
            self.transactions.append(f"Withdrawal: -${amount:.2f}")
            print(f"✓ Withdraw ${amount:.2f}")
        else:
            print("Invalid amount!")

    def show_balance(self):
        print(f"Balance: ${self.balance:.2f}")

    def show_transactions(self):
        print("\nTransaction History:")
        for transaction in self.transactions:
            print(f"- {transaction}")
    
def project_18_bank_account():
    """Bank account simulator"""
    print("=== Bank Account ===")
    name = input("Enter account owner name: ")
    account = BankAccount(name)

    while True:
        print(f"\n=== {name}'s Account ===")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check balance")
        print("4. Transaction history")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = float(input("Enter amount to deposit: $"))
            account.deposit(amount)
        elif choice == "2":
            amount = float(input("Enter amount to withdraw: $"))
            account.withdraw(amount)
        elif choice == "3":
            account.show_balance()
        elif choice == "4":
            account.show_transactions()
        elif choice == "5":
            break
project_18_bank_account()