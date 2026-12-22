"""Custom module to perform common string operations."""


def to_upper(text: str) -> str:
    return text.upper()


def to_lower(text: str) -> str:
    return text.lower()


def reverse_text(text: str) -> str:
    return text[::-1]


def count_vowels(text: str) -> int:
    vowels = set("aeiouAEIOU")
    return sum(1 for ch in text if ch in vowels)


def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def word_count(text: str) -> int:
    return len(text.split())
