# import sys
# from typing import List, Dict
# from .manager import TodoManager
# from .models import Task

# def get_display_mapping(manager: TodoManager) -> Dict[int, int]:
#     """Maps sequential menu IDs (1, 2, 3...) to persistent task IDs."""
#     tasks = manager.list_tasks()
#     return {i + 1: task.id for i, task in enumerate(tasks)}

# def print_tasks(manager: TodoManager):
#     tasks = manager.list_tasks()
#     if not tasks:
#         print("\nNo tasks found.")
#     else:
#         print(f"\n{'#':<4} {'Status':<10} {'Description'}")
#         print("-" * 40)
#         for i, task in enumerate(tasks):
#             status = "[X]" if task.is_completed else "[ ]"
#             # Display sequential ID (i + 1) to user
#             print(f"{i+1:<4} {status:<10} {task.description}")

# def get_menu_id_input(prompt: str, mapping: Dict[int, int]) -> int:
#     """Gets a sequential ID from user and returns the mapped persistent ID."""
#     while True:
#         try:
#             val = input(prompt).strip()
#             if not val:
#                 continue
#             menu_id = int(val)
#             if menu_id in mapping:
#                 return mapping[menu_id]
#             print(f"Error: No task found with menu number {menu_id}. Check 'List tasks'.")
#         except ValueError:
#             print("Error: Please enter a valid numeric number from the list.")

# def run_cli():
#     manager = TodoManager()

#     while True:
#         print("\n--- TODO MENU ---")
#         print("1. Add task")
#         print("2. Delete task")
#         print("3. List tasks")
#         print("4. Complete task")
#         print("5. Update task")
#         print("6. Exit")

#         choice = input("\nSelect an option (1-6): ").strip()

#         # Fresh mapping for each operation to ensure accuracy
#         mapping = get_display_mapping(manager)

#         if choice == "1":
#             description = input("Enter task description: ").strip()
#             if not description:
#                 print("Error: Task description cannot be empty", file=sys.stderr)
#                 continue
#             try:
#                 task = manager.add_task(description)
#                 print(f"Added task: {task.description}")
#             except ValueError as e:
#                 print(f"Error: {e}", file=sys.stderr)

#         elif choice == "2":
#             if not mapping:
#                 print("No tasks to delete.")
#                 continue
#             real_id = get_menu_id_input("Enter task number to delete: ", mapping)
#             if manager.delete_task(real_id):
#                 print(f"Task deleted.")
#             else:
#                 print(f"Error: Task not found.", file=sys.stderr)

#         elif choice == "3":
#             print_tasks(manager)

#         elif choice == "4":
#             if not mapping:
#                 print("No tasks to complete.")
#                 continue
#             real_id = get_menu_id_input("Enter task number to complete: ", mapping)
#             if manager.complete_task(real_id):
#                 print(f"Task marked as completed.")
#             else:
#                 print(f"Error: Task not found.", file=sys.stderr)

#         elif choice == "5":
#             if not mapping:
#                 print("No tasks to update.")
#                 continue
#             real_id = get_menu_id_input("Enter task number to update: ", mapping)
#             description = input("Enter new task description: ").strip()
#             if not description:
#                 print("Error: Task description cannot be empty", file=sys.stderr)
#                 continue
#             try:
#                 if manager.update_task(real_id, description):
#                     print(f"Task updated.")
#                 else:
#                     print(f"Error: Task not found.", file=sys.stderr)
#             except ValueError as e:
#                 print(f"Error: {e}", file=sys.stderr)

#         elif choice == "6":
#             print("Goodbye!")
#             break

#         elif not choice:
#             continue

#         else:
#             print("Invalid choice. Please select 1-6.")


import sys
from typing import Dict
from datetime import datetime

from .manager import TodoManager
from .models import Priority


def get_display_mapping(manager: TodoManager) -> Dict[int, int]:
    tasks = manager.list_tasks()
    return {i + 1: task.id for i, task in enumerate(tasks)}


def print_tasks(manager: TodoManager):
    tasks = manager.list_tasks()
    if not tasks:
        print("\nNo tasks found.")
        return

    print(f"\n{'#':<4} {'Done':<6} {'Priority':<8} {'Category':<12} {'Due':<12} Description")
    print("-" * 70)

    for i, task in enumerate(tasks):
        done = "✔" if task.is_completed else "✘"
        priority = task.priority.value
        category = task.category
        due = task.due_at.strftime("%Y-%m-%d") if task.due_at else "-"
        print(f"{i+1:<4} {done:<6} {priority:<8} {category:<12} {due:<12} {task.description}")


def get_menu_id_input(prompt: str, mapping: Dict[int, int]) -> int:
    while True:
        try:
            val = input(prompt).strip()
            menu_id = int(val)
            if menu_id in mapping:
                return mapping[menu_id]
            print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")


def input_priority() -> Priority:
    print("Priority: 1 = Low, 2 = Medium, 3 = High")
    p = input("Choose priority (default 1): ").strip()
    return {
        "1": Priority.LOW,
        "2": Priority.MEDIUM,
        "3": Priority.HIGH
    }.get(p, Priority.LOW)


def input_due_date():
    due = input("Due date (YYYY-MM-DD) or leave blank: ").strip()
    if not due:
        return None
    try:
        return datetime.fromisoformat(due)
    except ValueError:
        print("Invalid date format. Skipping due date.")
        return None


def run_cli():
    manager = TodoManager()

    while True:
        print("\n--- TODO MENU ---")
        print("1. Add task")
        print("2. Delete task")
        print("3. List tasks")
        print("4. Complete task")
        print("5. Update task")
        print("6. Exit")

        choice = input("\nSelect option (1-6): ").strip()
        mapping = get_display_mapping(manager)

        if choice == "1":
            description = input("Task description: ").strip()
            if not description:
                print("Description cannot be empty.")
                continue

            priority = input_priority()
            category = input("Category (default: General): ").strip() or "General"
            due_at = input_due_date()

            manager.add_task(
                description=description,
                priority=priority,
                category=category,
                due_at=due_at
            )
            print("Task added.")

        elif choice == "2":
            if not mapping:
                print("No tasks to delete.")
                continue
            task_id = get_menu_id_input("Task number to delete: ", mapping)
            manager.delete_task(task_id)
            print("Task deleted.")

        elif choice == "3":
            print_tasks(manager)

        elif choice == "4":
            if not mapping:
                print("No tasks to complete.")
                continue
            task_id = get_menu_id_input("Task number to complete: ", mapping)
            manager.complete_task(task_id)
            print("Task marked as completed.")

        elif choice == "5":
            if not mapping:
                print("No tasks to update.")
                continue
            task_id = get_menu_id_input("Task number to update: ", mapping)
            new_desc = input("New description: ").strip()
            if not new_desc:
                print("Description cannot be empty.")
                continue
            manager.update_task(task_id, new_desc)
            print("Task updated.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")
