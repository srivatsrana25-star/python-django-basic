# 10. Function to check Armstrong number.


def is_armstrong(num: int) -> bool:
    if num < 0:
        return False
    digits = str(num)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == num


if __name__ == "__main__":
    n = int(input("Enter a non-negative integer: "))
    print(f"{n} is an Armstrong number: {is_armstrong(n)}")
