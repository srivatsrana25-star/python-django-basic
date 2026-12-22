"""Final Assessment 3: Interactive CLI Quiz Game."""

import random

QUESTIONS = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": "def",
        "category": "Python",
    },
    {
        "question": "Which data type is immutable in Python?",
        "options": ["list", "dict", "set", "tuple"],
        "answer": "tuple",
        "category": "Python",
    },
    {
        "question": "What is the output of print(2 ** 3)?",
        "options": ["6", "8", "9", "5"],
        "answer": "8",
        "category": "Python",
    },
    {
        "question": "Which module is used to work with JSON data in Python?",
        "options": ["json", "csv", "os", "math"],
        "answer": "json",
        "category": "Python",
    },
    {
        "question": "Which block always executes whether an exception occurs or not?",
        "options": ["except", "else", "finally", "catch"],
        "answer": "finally",
        "category": "Python",
    },
    {
        "question": "Which method adds a single element to the end of a list?",
        "options": ["add()", "append()", "push()", "insert_end()"],
        "answer": "append()",
        "category": "Python",
    },
    {
        "question": "What does OOP stand for?",
        "options": [
            "Open Operational Protocol",
            "Object-Oriented Programming",
            "Ordered Output Processing",
            "Object-Only Python",
        ],
        "answer": "Object-Oriented Programming",
        "category": "General",
    },
    {
        "question": "Which function returns the number of items in a sequence?",
        "options": ["count()", "size()", "len()", "length()"],
        "answer": "len()",
        "category": "Python",
    },
    {
        "question": "Which symbol is used for single-line comments in Python?",
        "options": ["//", "#", "--", "/*"],
        "answer": "#",
        "category": "Python",
    },
    {
        "question": "Which built-in function converts a string '42' to an integer?",
        "options": ["str()", "float()", "int()", "ord()"],
        "answer": "int()",
        "category": "Python",
    },
]


def get_grade(percent: float) -> str:
    if percent >= 90:
        return "A+ (Excellent!)"
    if percent >= 75:
        return "A (Great job!)"
    if percent >= 60:
        return "B (Good effort!)"
    if percent >= 40:
        return "C (Keep practicing!)"
    return "D (Needs review.)"


def play_round(question_bank: list[dict]) -> None:
    quiz = question_bank[:]
    random.shuffle(quiz)
    score = 0
    total = len(quiz)

    print(f"\nStarting Quiz with {total} questions! Enter A, B, C, or D.\n")
    labels = ["A", "B", "C", "D"]

    for idx, item in enumerate(quiz, start=1):
        print(f"Q{idx}. [{item['category']}] {item['question']}")
        options = item["options"][:]
        random.shuffle(options)
        option_map = {}
        for label, option in zip(labels, options):
            option_map[label] = option
            print(f"   {label}. {option}")

        while True:
            choice = input("Your answer (A/B/C/D): ").strip().upper()
            if choice in option_map:
                break
            print("Invalid input. Please enter A, B, C, or D.")

        if option_map[choice] == item["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer: {item['answer']}\n")

    percent = (score / total) * 100
    print("=== QUIZ RESULTS ===")
    print(f"Score      : {score}/{total}")
    print(f"Percentage : {percent:.1f}%")
    print(f"Grade      : {get_grade(percent)}")


def main() -> None:
    print("=== WELCOME TO THE PYTHON QUIZ GAME ===")
    while True:
        play_round(QUESTIONS)
        again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
