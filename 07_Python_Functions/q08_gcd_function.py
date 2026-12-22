# 8. Function to find GCD of two numbers.


def find_gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    num1 = int(input("Enter first integer: "))
    num2 = int(input("Enter second integer: "))
    print(f"GCD of {num1} and {num2} is {find_gcd(num1, num2)}")
