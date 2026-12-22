# 10. Write a program to back up a file by copying its contents into another file.

import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
source_path = BASE_DIR / "sample.txt"
backup_path = BASE_DIR / "sample_backup.txt"

shutil.copyfile(source_path, backup_path)
print(f"Backup created successfully: {source_path.name} -> {backup_path.name}")
