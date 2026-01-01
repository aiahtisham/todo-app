# Implementation Plan: Todo App Upgrades

**Branch**: `todo-upgrades` | **Date**: 2026-01-01 | **Spec**: `/specs/todo_upgrades/spec.md`

## Summary

The goal is to upgrade the existing CLI todo app with organization (priorities, categories) and automation (recurring tasks, due dates, notifications). We will enhance the `Task` model, update the `TodoManager` for search/filter/sort logic, and extend the `cli.py` to handle more complex inputs and displays.

## Technical Context

**Language/Version**: Python 3.12+
**Primary Dependencies**: None (Standard Library only)
**Storage**: JSON file (`tasks.json`)
**Testing**: pytest (to be added)
**Target Platform**: CLI (Windows/macOS/Linux)
**Project Type**: Single project
**Performance Goals**: Instant response for list/filter operations on up to 1000 tasks.
**Constraints**: Keep it zero-dependency where possible. Use `plyer` or platform-specific CLI for notifications if allowed, otherwise standard print/ANSI. (Given rule: "standard library only" is preferred, but for notifications we might need a small helper).

## Project Structure

### Documentation (this feature)

```text
specs/todo_upgrades/
├── plan.md              # This file
├── spec.md              # Feature specification
└── tasks.md             # Task list
```

### Source Code

```text
src/todo/
├── models.py            # Updated Task dataclass
├── manager.py           # Updated TodoManager with search/filter/sort
└── cli.py               # Updated CLI with new menus
```

## Implementation Phases

### Phase 1: Data Model & Storage
- Update `Task` dataclass in `models.py`.
- Update `TodoManager._save` and `_load` to handle new fields.
- Add migration logic for existing `tasks.json`.

### Phase 2: Organization Logic
- Implement `list_tasks` extensions in `TodoManager`:
    - Filtering by category, priority, status.
    - Searching by description keyword.
    - Sorting by due date, priority, or alpha.

### Phase 3: Intelligent Features
- Implement recurring task logic (creating new tasks when old ones finish).
- Implement due date checking and notification trigger.

### Phase 4: CLI Updates
- Update `Add task` to prompted for priority/category/due date.
- Add `Search` and `Filter` sub-menus.
- Update list display to show new metadata.

---

📋 Architectural decision detected: Transitioning from a simple task list to a managed list with complex filtering and recurring logic. Document reasoning and tradeoffs? Run `/sp.adr complex-task-management`.
