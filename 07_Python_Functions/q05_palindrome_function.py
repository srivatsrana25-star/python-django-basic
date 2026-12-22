# 5. Function to check if a word is palindrome.


def is_palindrome(word: str) -> bool:
    cleaned = "".join(ch.lower() for ch in word if ch.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    text = input("Enter a word: ")
    print(f"'{text}' is palindrome: {is_palindrome(text)}")
