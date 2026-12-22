# 6. Function to count vowels in a string.


def count_vowels(text: str) -> int:
    vowels = set("aeiouAEIOU")
    return sum(1 for ch in text if ch in vowels)


if __name__ == "__main__":
    user_text = input("Enter a string: ")
    print(f"Number of vowels: {count_vowels(user_text)}")
