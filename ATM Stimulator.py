class ATM:
    def __init__(self, balance=0):
        """Initialize ATM with a starting balance"""
        self.balance = balance
    def check_balance(self):
        """Display current balance"""
        print(f"\n Current Balance: {self.balance}")
    def deposit(self, amount):
        """Deposit money into ATM"""
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New Balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")
    def withdraw(self, amount):
        """Withdraw money from ATM"""
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"Withdrawn {amount}. New Balance: {self.balance}")
class ATMController:
    def __init__(self):
        """Controller to manage ATM operations"""
        self.atm = ATM(balance=1000)
    def menu(self):
        """Display menu and handle user choices"""
        while True:
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                self.atm.check_balance()
            elif choice == "2":
                try:
                    amount = float(input("Enter amount to deposit: "))
                    self.atm.deposit(amount)
                except ValueError:
                    print("Please enter a valid number.")
            elif choice == "3":
                try:
                    amount = float(input("Enter amount to withdraw: "))
                    self.atm.withdraw(amount)
                except ValueError:
                    print("Please enter a valid number.")
            elif choice == "4":
                print("👋 Thank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid choice, please try again.")
if __name__ == "__main__":
    app = ATMController()
    app.menu()
