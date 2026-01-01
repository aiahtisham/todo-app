import sys
from typing import List, Dict
from .manager import TodoManager
from .models import Task

def get_display_mapping(manager: TodoManager) -> Dict[int, int]:
    """Maps sequential menu IDs (1, 2, 3...) to persistent task IDs."""
    tasks = manager.list_tasks()
    return {i + 1: task.id for i, task in enumerate(tasks)}

def print_tasks(manager: TodoManager):
    tasks = manager.list_tasks()
    if not tasks:
        print("\nNo tasks found.")
    else:
        print(f"\n{'#':<4} {'Status':<10} {'Description'}")
        print("-" * 40)
        for i, task in enumerate(tasks):
            status = "[X]" if task.is_completed else "[ ]"
            # Display sequential ID (i + 1) to user
            print(f"{i+1:<4} {status:<10} {task.description}")

def get_menu_id_input(prompt: str, mapping: Dict[int, int]) -> int:
    """Gets a sequential ID from user and returns the mapped persistent ID."""
    while True:
        try:
            val = input(prompt).strip()
            if not val:
                continue
            menu_id = int(val)
            if menu_id in mapping:
                return mapping[menu_id]
            print(f"Error: No task found with menu number {menu_id}. Check 'List tasks'.")
        except ValueError:
            print("Error: Please enter a valid numeric number from the list.")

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

        choice = input("\nSelect an option (1-6): ").strip()

        # Fresh mapping for each operation to ensure accuracy
        mapping = get_display_mapping(manager)

        if choice == "1":
            description = input("Enter task description: ").strip()
            if not description:
                print("Error: Task description cannot be empty", file=sys.stderr)
                continue
            try:
                task = manager.add_task(description)
                print(f"Added task: {task.description}")
            except ValueError as e:
                print(f"Error: {e}", file=sys.stderr)

        elif choice == "2":
            if not mapping:
                print("No tasks to delete.")
                continue
            real_id = get_menu_id_input("Enter task number to delete: ", mapping)
            if manager.delete_task(real_id):
                print(f"Task deleted.")
            else:
                print(f"Error: Task not found.", file=sys.stderr)

        elif choice == "3":
            print_tasks(manager)

        elif choice == "4":
            if not mapping:
                print("No tasks to complete.")
                continue
            real_id = get_menu_id_input("Enter task number to complete: ", mapping)
            if manager.complete_task(real_id):
                print(f"Task marked as completed.")
            else:
                print(f"Error: Task not found.", file=sys.stderr)

        elif choice == "5":
            if not mapping:
                print("No tasks to update.")
                continue
            real_id = get_menu_id_input("Enter task number to update: ", mapping)
            description = input("Enter new task description: ").strip()
            if not description:
                print("Error: Task description cannot be empty", file=sys.stderr)
                continue
            try:
                if manager.update_task(real_id, description):
                    print(f"Task updated.")
                else:
                    print(f"Error: Task not found.", file=sys.stderr)
            except ValueError as e:
                print(f"Error: {e}", file=sys.stderr)

        elif choice == "6":
            print("Goodbye!")
            break

        elif not choice:
            continue

        else:
            print("Invalid choice. Please select 1-6.")
