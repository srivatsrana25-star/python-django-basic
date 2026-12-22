# 5. Write a program to use 'finally' for resource cleanup.

from pathlib import Path

file_path = Path(__file__).resolve().parent / "cleanup_demo.txt"
file_obj = None

try:
    file_obj = open(file_path, "w", encoding="utf-8")
    file_obj.write("Demonstrating finally block for cleanup.\n")
    print("Data written successfully.")
except OSError as err:
    print(f"File error: {err}")
finally:
    if file_obj is not None and not file_obj.closed:
        file_obj.close()
        print("Resource cleanup complete: file closed in 'finally' block.")
