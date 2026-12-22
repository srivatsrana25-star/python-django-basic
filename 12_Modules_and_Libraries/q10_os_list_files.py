# 10. Use os module to list files in a directory.

import os

target_dir = input("Enter directory path (press Enter for current script folder): ").strip()
if not target_dir:
    target_dir = os.path.dirname(os.path.abspath(__file__))

if os.path.isdir(target_dir):
    print(f"\nEntries in '{target_dir}':")
    for entry in sorted(os.listdir(target_dir)):
        full_path = os.path.join(target_dir, entry)
        kind = "DIR " if os.path.isdir(full_path) else "FILE"
        print(f"  [{kind}] {entry}")
else:
    print(f"Error: '{target_dir}' is not a valid directory.")
