"""Final Assessment 1: To-Do List CLI (with JSON persistence)."""

import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "tasks.json"


def load_tasks() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def next_id(tasks: list[dict]) -> int:
    return max((t["id"] for t in tasks), default=0) + 1


def show_tasks(tasks: list[dict], heading: str = "Your Tasks") -> None:
    print(f"\n=== {heading} ===")
    if not tasks:
        print("  (No tasks found.)")
        return
    for task in tasks:
        status = "x" if task["done"] else " "
        print(
            f"  [{status}] #{task['id']} | {task['title']} "
            f"(Priority: {task['priority']}, Created: {task['created_at']})"
        )


def add_task(tasks: list[dict]) -> None:
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    priority = input("Priority (Low/Medium/High) [Medium]: ").strip().title()
    if priority not in {"Low", "Medium", "High"}:
        priority = "Medium"
    task = {
        "id": next_id(tasks),
        "title": title,
        "priority": priority,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: '{title}'.")


def find_task(tasks: list[dict], task_id: int) -> dict | None:
    return next((t for t in tasks if t["id"] == task_id), None)


def toggle_task(tasks: list[dict]) -> None:
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Enter task ID to toggle done/pending: "))
    except ValueError:
        print("Please enter a valid task ID number.")
        return
    task = find_task(tasks, task_id)
    if not task:
        print(f"Task #{task_id} not found.")
        return
    task["done"] = not task["done"]
    save_tasks(tasks)
    state = "completed" if task["done"] else "pending"
    print(f"Task #{task_id} marked as {state}.")


def delete_task(tasks: list[dict]) -> None:
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Please enter a valid task ID number.")
        return
    task = find_task(tasks, task_id)
    if not task:
        print(f"Task #{task_id} not found.")
        return
    tasks.remove(task)
    save_tasks(tasks)
    print(f"Deleted task #{task_id}: '{task['title']}'.")


def search_tasks(tasks: list[dict]) -> None:
    keyword = input("Enter keyword to search: ").strip().lower()
    matches = [t for t in tasks if keyword in t["title"].lower()]
    show_tasks(matches, heading=f"Search Results for '{keyword}'")


def clear_completed(tasks: list[dict]) -> list[dict]:
    remaining = [t for t in tasks if not t["done"]]
    removed_count = len(tasks) - len(remaining)
    save_tasks(remaining)
    print(f"Removed {removed_count} completed task(s).")
    return remaining


def main() -> None:
    tasks = load_tasks()
    while True:
        print("\n--- TO-DO LIST CLI ---")
        print("1. View all tasks")
        print("2. Add a task")
        print("3. Toggle task status (Done/Pending)")
        print("4. Delete a task")
        print("5. Search tasks")
        print("6. Clear completed tasks")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            toggle_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_tasks(tasks)
        elif choice == "6":
            tasks = clear_completed(tasks)
        elif choice == "7":
            print("Goodbye! Tasks saved to tasks.json.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
