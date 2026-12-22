# Skytus Internship (8th Semester) — Python Basic Solutions

Complete Python 3 solutions for all 13 sections (144 programs/projects) from the assessment screenshots. All scripts use only the Python standard library — no `pip install` is required.

## Folder Structure

| Folder | Topic | Questions |
|---|---|---:|
| `01_Python_Setup_and_Basics/` | Python Setup & Basics | 9 |
| `02_Operators_and_Expressions/` | Operators & Expressions | 10 |
| `03_Python_String_Handling/` | Strings (1–10) & Lists (11–20) | 20 |
| `04_Python_Data_Structures/` | Tuples (1–3), Sets (4–10), Dictionaries (11–20) | 20 |
| `05_Python_Conditional_Statements/` | Conditional Statements | 10 |
| `06_Python_Loops/` | Python: Loops | 10 |
| `07_Python_Functions/` | Python: Functions | 10 |
| `08_File_Handling/` | File Handling (+ `sample.txt`, `sample2.txt`, `sample.csv`) | 10 |
| `09_Error_Handling/` | Error Handling | 10 |
| `10_OOP_Basics/` | OOP Basics | 10 |
| `11_OOP_Advanced/` | OOP Advanced | 10 |
| `12_Modules_and_Libraries/` | Modules & Libraries (+ `custom_math.py`, `string_ops.py`, `shapes/`) | 10 |
| `13_Final_Assessment/` | Final Assessment Projects (all 5 implemented; portal asks for Any 2) | 5 |

**Total:** 144 solutions

## Running Any Script

From this directory in PowerShell or Command Prompt:

```powershell
python 01_Python_Setup_and_Basics\q01_name_age_city.py
python 12_Modules_and_Libraries\q06_use_shapes_package.py
python 13_Final_Assessment\01_todo_list_cli.py
```

## Notes

- **File Handling (`08_File_Handling/`)** uses paths relative to each script (`Path(__file__).resolve().parent`), so the scripts work regardless of your current working directory. Sample files (`sample.txt`, `sample2.txt`, `sample.csv`) are included.
- **Modules & Libraries (`12_Modules_and_Libraries/`)** includes custom modules (`custom_math.py`, `string_ops.py`) and the `shapes` package (`circle.py`, `rectangle.py`).
- **Final Assessment (`13_Final_Assessment/`)**:
  1. `01_todo_list_cli.py` — Menu-driven To-Do List with JSON persistence (`tasks.json`).
  2. `02_bank_management_system.py` — OOP Bank System with deposits, withdrawals, transfers, statements, and JSON persistence (`accounts.json`).
  3. `03_quiz_game.py` — Randomized CLI Quiz Game with scoring, grade, and replay.
  4. `04_weather_app_api.py` — Live weather CLI using the free, no-key Open-Meteo API via `urllib.request` (requires internet access).
  5. `05_simple_ecommerce_cart.py` — Product catalog, shopping cart, stock checks, coupon codes (`SAVE10`, `WELCOME20`), 5% tax, and checkout.
