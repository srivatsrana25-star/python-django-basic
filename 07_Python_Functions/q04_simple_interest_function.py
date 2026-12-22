# 4. Function to calculate simple interest.


def simple_interest(principal: float, rate: float, time: float) -> float:
    return (principal * rate * time) / 100


if __name__ == "__main__":
    p = float(input("Enter principal amount: "))
    r = float(input("Enter annual interest rate (%): "))
    t = float(input("Enter time (in years): "))
    si = simple_interest(p, r, t)
    print(f"Simple Interest = {si:.2f}")
    print(f"Total Amount    = {p + si:.2f}")
