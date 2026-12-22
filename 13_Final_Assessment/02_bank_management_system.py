"""Final Assessment 2: Bank Management System (OOP + JSON persistence)."""

import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "accounts.json"


class Account:
    def __init__(
        self,
        account_no: str,
        holder: str,
        account_type: str = "Savings",
        balance: float = 0.0,
        transactions: list[dict] | None = None,
    ):
        self.account_no = account_no
        self.holder = holder
        self.account_type = account_type
        self.balance = float(balance)
        self.transactions = transactions if transactions is not None else []

    def _log(self, kind: str, amount: float, note: str = "") -> None:
        self.transactions.append(
            {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "type": kind,
                "amount": round(amount, 2),
                "balance_after": round(self.balance, 2),
                "note": note,
            }
        )

    def deposit(self, amount: float, note: str = "Cash Deposit") -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        self._log("DEPOSIT", amount, note)

    def withdraw(self, amount: float, note: str = "Cash Withdrawal") -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self._log("WITHDRAW", amount, note)

    def to_dict(self) -> dict:
        return {
            "account_no": self.account_no,
            "holder": self.holder,
            "account_type": self.account_type,
            "balance": round(self.balance, 2),
            "transactions": self.transactions,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Account":
        return cls(
            account_no=data["account_no"],
            holder=data["holder"],
            account_type=data.get("account_type", "Savings"),
            balance=data.get("balance", 0.0),
            transactions=data.get("transactions", []),
        )


class BankSystem:
    def __init__(self, data_file: Path = DATA_FILE):
        self.data_file = data_file
        self.accounts: dict[str, Account] = {}
        self.load()

    def load(self) -> None:
        if not self.data_file.exists():
            return
        try:
            raw = json.loads(self.data_file.read_text(encoding="utf-8"))
            self.accounts = {acc_no: Account.from_dict(info) for acc_no, info in raw.items()}
        except (json.JSONDecodeError, OSError, KeyError):
            self.accounts = {}

    def save(self) -> None:
        payload = {acc_no: acc.to_dict() for acc_no, acc in self.accounts.items()}
        self.data_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def generate_account_no(self) -> str:
        next_num = 1001 + len(self.accounts)
        while str(next_num) in self.accounts:
            next_num += 1
        return str(next_num)

    def create_account(self, holder: str, account_type: str, initial_deposit: float) -> Account:
        if not holder.strip():
            raise ValueError("Account holder name cannot be empty.")
        if initial_deposit < 0:
            raise ValueError("Initial deposit cannot be negative.")
        acc_no = self.generate_account_no()
        acc = Account(acc_no, holder.strip(), account_type, 0.0)
        if initial_deposit > 0:
            acc.deposit(initial_deposit, "Initial Deposit")
        self.accounts[acc_no] = acc
        self.save()
        return acc

    def get_account(self, acc_no: str) -> Account:
        if acc_no not in self.accounts:
            raise KeyError(f"Account '{acc_no}' not found.")
        return self.accounts[acc_no]

    def transfer(self, from_no: str, to_no: str, amount: float) -> None:
        if from_no == to_no:
            raise ValueError("Cannot transfer to the same account.")
        sender = self.get_account(from_no)
        receiver = self.get_account(to_no)
        sender.withdraw(amount, f"Transfer to {to_no}")
        receiver.deposit(amount, f"Transfer from {from_no}")
        self.save()


def print_statement(account: Account) -> None:
    print(f"\n=== Statement for {account.holder} (#{account.account_no}) ===")
    print(f"Type: {account.account_type} | Balance: ₹{account.balance:,.2f}")
    if not account.transactions:
        print("  No transactions yet.")
        return
    for tx in account.transactions[-10:]:
        print(
            f"  {tx['time']} | {tx['type']:8s} | ₹{tx['amount']:>10,.2f} | "
            f"Bal: ₹{tx['balance_after']:>10,.2f} | {tx['note']}"
        )


def main() -> None:
    bank = BankSystem()
    while True:
        print("\n--- BANK MANAGEMENT SYSTEM ---")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. Check Balance & Statement")
        print("6. List All Accounts")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()
        try:
            if choice == "1":
                holder = input("Enter holder name: ")
                acc_type = input("Account type (Savings/Current) [Savings]: ").strip().title()
                if acc_type not in {"Savings", "Current"}:
                    acc_type = "Savings"
                initial = float(input("Initial deposit amount: ₹"))
                acc = bank.create_account(holder, acc_type, initial)
                print(f"Account created! Account No: {acc.account_no}, Balance: ₹{acc.balance:,.2f}")
            elif choice == "2":
                acc = bank.get_account(input("Enter account number: ").strip())
                amount = float(input("Enter deposit amount: ₹"))
                acc.deposit(amount)
                bank.save()
                print(f"Deposited ₹{amount:,.2f}. New Balance: ₹{acc.balance:,.2f}")
            elif choice == "3":
                acc = bank.get_account(input("Enter account number: ").strip())
                amount = float(input("Enter withdrawal amount: ₹"))
                acc.withdraw(amount)
                bank.save()
                print(f"Withdrew ₹{amount:,.2f}. New Balance: ₹{acc.balance:,.2f}")
            elif choice == "4":
                src = input("From account number: ").strip()
                dst = input("To account number: ").strip()
                amount = float(input("Amount to transfer: ₹"))
                bank.transfer(src, dst, amount)
                print(f"Transferred ₹{amount:,.2f} from #{src} to #{dst}.")
            elif choice == "5":
                acc = bank.get_account(input("Enter account number: ").strip())
                print_statement(acc)
            elif choice == "6":
                if not bank.accounts:
                    print("No accounts found.")
                else:
                    print("\n--- All Accounts ---")
                    for acc in bank.accounts.values():
                        print(f"  #{acc.account_no} | {acc.holder} | {acc.account_type} | ₹{acc.balance:,.2f}")
            elif choice == "7":
                print("Thank you for using the Bank Management System!")
                break
            else:
                print("Invalid option. Please choose 1-7.")
        except (ValueError, KeyError) as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
