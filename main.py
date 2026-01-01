from src.todo.cli import run_cli

def main():
    run_cli()

if __name__ == "__main__":
    main()


# import json
# import os
# import argparse

# FILE = "tasks.json"  # tasks stored in the same folder

# # Load tasks from file
# def load_tasks():
#     if not os.path.exists(FILE):
#         return []
#     with open(FILE, "r") as f:
#         return json.load(f)

# # Save tasks to file
# def save_tasks(tasks):
#     with open(FILE, "w") as f:
#         json.dump(tasks, f, indent=2)

# # Add a task
# def add_task(desc):
#     tasks = load_tasks()
#     task_id = 1 if not tasks else tasks[-1]["id"] + 1
#     tasks.append({"id": task_id, "desc": desc, "done": False})
#     save_tasks(tasks)
#     print(f"Added task [{task_id}]: {desc}")

# # List tasks
# def list_tasks():
#     tasks = load_tasks()
#     if not tasks:
#         print("No tasks found.")
#         return
#     for t in tasks:
#         status = "✓" if t["done"] else "✗"
#         print(f"[{t['id']}] {t['desc']} [{status}]")

# # Complete a task
# def complete_task(task_id):
#     tasks = load_tasks()
#     for t in tasks:
#         if t["id"] == task_id:
#             t["done"] = True
#             save_tasks(tasks)
#             print(f"Task [{task_id}] completed.")
#             return
#     print(f"Task [{task_id}] not found.")

# # Update a task
# def update_task(task_id, new_desc):
#     tasks = load_tasks()
#     for t in tasks:
#         if t["id"] == task_id:
#             t["desc"] = new_desc
#             save_tasks(tasks)
#             print(f"Task [{task_id}] updated.")
#             return
#     print(f"Task [{task_id}] not found.")

# # Delete a task
# def delete_task(task_id):
#     tasks = load_tasks()
#     for i, t in enumerate(tasks):
#         if t["id"] == task_id:
#             tasks.pop(i)
#             save_tasks(tasks)
#             print(f"Task [{task_id}] deleted.")
#             return
#     print(f"Task [{task_id}] not found.")

# # CLI
# def main():
#     parser = argparse.ArgumentParser(description="Simple Todo CLI")
#     sub = parser.add_subparsers(dest="command")

#     # add
#     add = sub.add_parser("add")
#     add.add_argument("desc", type=str, help="Task description")

#     # list
#     sub.add_parser("list")

#     # complete
#     complete = sub.add_parser("complete")
#     complete.add_argument("id", type=int, help="Task ID")

#     # update
#     update = sub.add_parser("update")
#     update.add_argument("id", type=int, help="Task ID")
#     update.add_argument("desc", type=str, help="New description")

#     # delete
#     delete = sub.add_parser("delete")
#     delete.add_argument("id", type=int, help="Task ID")

#     args = parser.parse_args()

#     if args.command == "add":
#         add_task(args.desc)
#     elif args.command == "list":
#         list_tasks()
#     elif args.command == "complete":
#         complete_task(args.id)
#     elif args.command == "update":
#         update_task(args.id, args.desc)
#     elif args.command == "delete":
#         delete_task(args.id)
#     else:
#         parser.print_help()

# if __name__ == "__main__":
#     main()
