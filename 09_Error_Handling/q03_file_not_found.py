# 3. Write a program to open a file and handle the "file not found" error.

filename = input("Enter filename to open: ").strip()

try:
    with open(filename, "r", encoding="utf-8") as f:
        print("\nFile contents:\n", f.read())
except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")
