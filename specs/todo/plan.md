# Implementation Plan: In-Memory Python Todo CLI

**Branch**: `todo-cli-base` | **Date**: 2026-01-01 | **Spec**: [specs/todo/spec.md](specs/todo/spec.md)
**Input**: Feature specification from `specs/todo/spec.md`

## Summary

The goal is to build a minimal, clean-architecture Python CLI tool for managing a todo list. The application will store tasks in memory (session-based) and support adding, listing, completing, updating, and deleting tasks. The technical approach involves using Python's `argparse` for CLI handling and a dedicated service class to manage business logic.

## Technical Context

**Language/Version**: Python 3.10+
**Primary Dependencies**: `argparse` (standard library)
**Storage**: N/A (In-memory `list` / `dict`)
**Testing**: `unittest` or `pytest` (standard library preferred for beginner-friendly design)
**Target Platform**: Cross-platform CLI
**Project Type**: Single project
**Performance Goals**: Sub-second execution for all CLI commands
**Constraints**: No external database; memory-only state

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Principle: Library-First**: Logic will be encapsulated in a `TodoManager` class that can be imported independently of the CLI.
- **Principle: CLI Interface**: Standard `argparse` implementation for the interface.
- **Principle: Test-First**: Tasks will be generated with a Red-Green-Refactor mindset.
- **Principle: Simplicity**: Minimalist code; avoid external dependencies where standard library suffices.

## Project Structure

### Documentation (this feature)

```text
specs/todo/
├── plan.md              # This file
├── spec.md              # Feature specification
└── tasks.md             # Implementation tasks (next step)
```

### Source Code (repository root)

```text
src/
├── todo/
│   ├── __init__.py
│   ├── cli.py           # Command parsing and output formatting
│   ├── manager.py       # Core business logic (TodoManager)
│   └── models.py        # Task data structures
└── main.py              # Entry point

tests/
├── __init__.py
├── test_cli.py          # Integration tests for CLI
└── test_manager.py      # Unit tests for business logic
```

**Structure Decision**: A single-project structure with a `src/` directory to separate implementation details from tests and documentation.

## Proposed Contracts

### Task Model
```python
class Task:
    id: int
    description: str
    is_completed: bool
```

### TodoManager Service
- `add_task(description: str) -> Task`
- `list_tasks() -> List[Task]`
- `complete_task(id: int) -> bool`
- `update_task(id: int, description: str) -> bool`
- `delete_task(id: int) -> bool`

## Risk Analysis

1. **State Persistence**: Users might expect tasks to save between sessions. **Mitigation**: Explicitly document that this is an in-memory application in the CLI help text.
2. **ID Collisions**: Simple counter-based IDs work for a single session but need care if the manager is reused. **Mitigation**: Use an internal atomic counter in `TodoManager`.
3. **CLI UX**: Poor error messages for invalid IDs. **Mitigation**: Specific error handling for `ValueError` and `IndexError`.

📋 Architectural decision detected: Clean Architecture vs Script-based implementation.
Document reasoning and tradeoffs? Run `/sp.adr architecture-choice`
