# 9. Write a program to log errors to a file instead of printing them.

import logging
from pathlib import Path

log_file = Path(__file__).resolve().parent / "error_log.txt"

logging.basicConfig(
    filename=str(log_file),
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

try:
    num = int(input("Enter a divisor for 100: "))
    result = 100 / num
    print(f"100 / {num} = {result}")
except Exception as err:
    logging.error("An error occurred while dividing: %s: %s", type(err).__name__, err)
    print(f"An error was logged to {log_file.name}.")
