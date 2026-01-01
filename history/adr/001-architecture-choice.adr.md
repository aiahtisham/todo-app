# ADR-001: Separation of Logic and Interface (Clean Architecture)

> **Scope**: Deciding on the structural approach for the Python Todo CLI.

- **Status:** Accepted
- **Date:** 2026-01-01
- **Feature:** todo
- **Context:** The application needs to be robust, testable, and beginner-friendly while fulfilling CLI requirements.

## Decision

We will use a **Separated Service/Manager Pattern** (Clean Architecture).
- Business logic (managing the tasks list) is contained within a `TodoManager` class in `manager.py`.
- Data structure is defined in `models.py`.
- CLI logic (parsing arguments, printing output) is contained in `cli.py` and `main.py`.

## Consequences

### Positive

- **Testability**: The `TodoManager` can be unit tested without simulating shell commands or parsing strings.
- **Maintainability**: Changes to the CLI interface (e.g., switching from `argparse` to `Click`) won't require changes to the core logic.
- **Reusability**: The logic can be easily reused if we later decide to add a web or GUI interface.
- **Readability**: Code is organized by responsibility rather than being a single large script.

### Negative

- **Initial Complexity**: Requires multiple files and imports, which is slightly more complex than a single-file script for a beginner.
- **Boilerplate**: Requires some boilerplate code for linking the pieces together.

## Alternatives Considered

### Alternative A: Single Script
All logic, CLI parsing, and global state in one `todo.py` file.
- **Why rejected**: Harder to test; logic becomes entangled with print statements; difficult to scale or refactor.

## References

- Feature Spec: specs/todo/spec.md
- Implementation Plan: specs/todo/plan.md
- Related ADRs: None
