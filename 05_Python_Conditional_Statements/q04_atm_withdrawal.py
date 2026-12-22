# 4. ATM withdrawal check: sufficient balance or not.

balance = 10000.0
print(f"Current balance: ₹{balance:.2f}")

amount = float(input("Enter withdrawal amount: ₹"))

if amount <= 0:
    print("Withdrawal amount must be greater than zero.")
elif amount <= balance:
    balance -= amount
    print(f"Withdrawal successful! Remaining balance: ₹{balance:.2f}")
else:
    print("Insufficient balance.")
