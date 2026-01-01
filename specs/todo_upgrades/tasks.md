# Tasks: Todo App Upgrades

**Input**: Design documents from `/specs/todo_upgrades/`
**Prerequisites**: plan.md (required), spec.md (required)

## Phase 1: Foundational (Blocking Prerequisites)

**Purpose**: Core model updates and storage handling.

- [ ] T001 Update `Task` model in `src/todo/models.py` with the following fields: `priority`, `category`, `due_at`, `recurrence`, `last_notified_at`.
- [ ] T002 Update `TodoManager._save` and `_load` in `src/todo/manager.py` to handle the new task fields and provide defaults for existing tasks.
- [ ] T003 [P] Implement `Priority` enum or constants in `src/todo/models.py`.

## Phase 2: User Story 1 - Task Organization (Priority: P1)

**Goal**: Enable priority and category assignment and display.

- [ ] T004 Update `TodoManager.add_task` in `src/todo/manager.py` to accept priority and category.
- [ ] T005 Update `print_tasks` and `run_cli` in `src/todo/cli.py` to display and input priority/category.

## Phase 3: User Story 2 - Search & Filter (Priority: P1)

**Goal**: Implement search and filtering logic.

- [ ] T006 Implement search functionality in `TodoManager` (e.g., `search_tasks(keyword)`) in `src/todo/manager.py`.
- [ ] T007 Implement filter functionality in `TodoManager` (e.g., `filter_tasks(status, priority, category)`) in `src/todo/manager.py`.
- [ ] T008 Implement sort functionality in `TodoManager` (e.g., `sort_tasks(by)`) in `src/todo/manager.py`.
- [ ] T009 [US2] Create new CLI sub-menu for "Search/Filter/Sort" in `src/todo/cli.py`.

## Phase 4: User Story 3 - Due Dates & Reminders (Priority: P2)

**Goal**: Add time-based features.

- [ ] T010 Update CLI to allow inputting due dates in a standard format (e.g., YYYY-MM-DD HH:MM).
- [ ] T011 Implement due date display and color-coding/status in `src/todo/cli.py`.
- [ ] T012 Implement simple notification check logic that prints warnings or uses a library if permitted.

## Phase 5: User Story 4 - Recurring Tasks (Priority: P3)

**Goal**: Automate task repetition.

- [ ] T013 Implement "next instance" logic for recurring tasks in `TodoManager`.
- [ ] T014 Update `TodoManager.complete_task` to handle recurring pattern (create new task).

---

## Dependencies & Execution Order

- **Phase 1**: Critical foundation.
- **Phase 2 & 3**: High priority usability.
- **Phase 4 & 5**: Advanced intelligence.
