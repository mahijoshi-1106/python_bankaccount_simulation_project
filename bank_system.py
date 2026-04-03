class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    # Deposit Method
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"✅ Deposited ₹{amount}")
        else:
            print("❌ Invalid deposit amount!")

    # Withdraw Method
    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Invalid withdrawal amount!")
        elif amount > self.balance:
            print("❌ Insufficient balance!")
        else:
            self.balance -= amount
            print(f"✅ Withdrawn ₹{amount}")

    # Balance Check
    def check_balance(self):
        print(f"💰 Current Balance: ₹{self.balance}")


class BankSystem:
    def __init__(self):
        self.accounts = {}

    def create_account(self):
        name = input("Enter Account Holder Name: ")
        if name in self.accounts:
            print("❌ Account already exists!")
        else:
            self.accounts[name] = BankAccount(name)
            print("✅ Account created successfully!")

    def perform_operations(self):
        name = input("Enter Account Holder Name: ")

        if name not in self.accounts:
            print("❌ Account not found!")
            return

        account = self.accounts[name]

        while True:
            print(f"\n--- Welcome {name} ---")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Exit")

            choice = input("Enter choice: ")

            if choice == '1':
                amount = float(input("Enter amount: "))
                account.deposit(amount)

            elif choice == '2':
                amount = float(input("Enter amount: "))
                account.withdraw(amount)

            elif choice == '3':
                account.check_balance()

            elif choice == '4':
                break

            else:
                print("❌ Invalid choice!")


# Run Program
if __name__ == "__main__":
    system = BankSystem()

    while True:
        print("\n===== Bank System =====")
        print("1. Create Account")
        print("2. Access Account")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            system.create_account()

        elif choice == '2':
            system.perform_operations()

        elif choice == '3':
            print("👋 Exiting system...")
            break

        else:
            print("❌ Invalid choice!")