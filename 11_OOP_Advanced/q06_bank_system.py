# 6. Create a Bank system with SavingsAccount and CurrentAccount classes.


class Account:
    def __init__(self, holder: str, balance: float = 0.0):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self.balance += amount
            print(f"[{self.holder}] Deposited ₹{amount:.2f}. Balance: ₹{self.balance:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= self.balance:
            self.balance -= amount
            print(f"[{self.holder}] Withdrew ₹{amount:.2f}. Balance: ₹{self.balance:.2f}")
        else:
            print(f"[{self.holder}] Insufficient funds.")


class SavingsAccount(Account):
    def __init__(self, holder: str, balance: float = 0.0, interest_rate: float = 4.0):
        super().__init__(holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self) -> None:
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        print(f"[{self.holder}] Interest added: ₹{interest:.2f}. Balance: ₹{self.balance:.2f}")


class CurrentAccount(Account):
    def __init__(self, holder: str, balance: float = 0.0, overdraft_limit: float = 5000.0):
        super().__init__(holder, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> None:
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print(f"[{self.holder}] Withdrew ₹{amount:.2f}. Balance: ₹{self.balance:.2f}")
        else:
            print(f"[{self.holder}] Exceeds overdraft limit.")


if __name__ == "__main__":
    savings = SavingsAccount("Meera", 10000, interest_rate=5.0)
    savings.add_interest()
    savings.withdraw(2000)

    current = CurrentAccount("Kabir", 2000, overdraft_limit=3000)
    current.withdraw(4500)
    current.withdraw(1000)
