# 2. Create a BankAccount class with deposit and withdraw methods.


class BankAccount:
    def __init__(self, holder_name: str, balance: float = 0.0):
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Deposited ₹{amount:.2f}. New balance: ₹{self.balance:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Withdrew ₹{amount:.2f}. New balance: ₹{self.balance:.2f}")


if __name__ == "__main__":
    account = BankAccount("Aarav", 1000)
    account.deposit(500)
    account.withdraw(300)
    account.withdraw(2000)
