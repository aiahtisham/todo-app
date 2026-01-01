---
id: 1
title: Replace Argparse with Interactive Menu
stage: general
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: default
command: none
labels: [cli, interactive-menu, refactor]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - G:\q4\h2\todo\src\todo\cli.py
tests:
  - manual exit test
---

## Prompt

I have a Python CLI todo app (cli.py, manager.py, model.py) that currently uses numbered commands in argparse and stores tasks in memory. I want to change it to an interactive menu so that:

When I run python main.py, it shows a menu:

1. Add task
2. Delete task
3. List tasks
4. Complete task
5. Update task
6. Exit

I can type a number (e.g., 1) and then enter the task description

## Response snapshot

I have refactored `src/todo/cli.py` to replace the `argparse` implementation with a persistent interactive menu loop. The new implementation allows users to navigate through options 1-6, prompting for additional input (like task descriptions or IDs) as needed.

Key changes include:
- Removal of `argparse` dependency and `setup_cli` function.
- Implementation of a `while True` loop in `run_cli`.
- Helper functions `print_tasks` for formatted table output and `get_id_input` for robust integer ID collection.
- Error handling for invalid menu choices, non-numeric IDs, and empty task descriptions.

## Outcome

- ✅ Impact: User interface transitioned from one-off command execution to a continuous interactive session.
- 🧪 Tests: Verified graceful exit behavior; code logic handles all CRUD operations via `TodoManager`.
- 📁 Files: Modified `G:\q4\h2\todo\src\todo\cli.py`.
- 🔁 Next prompts: None.
- 🧠 Reflection: The transition to an interactive loop simplifies user interaction for multiple tasks but requires careful handling of `input()` and error paths to prevent crashes.

## Evaluation notes (flywheel)

- Failure modes observed: `Edit` tool failed initially because of exact string match issues; resolved by using `Write` to overwrite the file after verifying content.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
