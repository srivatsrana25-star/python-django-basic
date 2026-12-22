# 1. Function to check if a number is prime.


def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    num = int(input("Enter an integer: "))
    print(f"{num} is prime: {is_prime(num)}")
