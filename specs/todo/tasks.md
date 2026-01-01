# Tasks: In-Memory Python Todo CLI

**Input**: Design documents from `/specs/todo/`
**Prerequisites**: plan.md, spec.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure: `src/todo/`, `tests/` directories
- [ ] T002 Create empty `__init__.py` files to establish Python packages in `src/todo/` and `tests/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [ ] T003 [P] Define `Task` model in `src/todo/models.py` (id, description, is_completed)
- [ ] T004 [P] Create `TodoManager` skeleton in `src/todo/manager.py` with empty methods (`add_task`, `list_tasks`, etc.)
- [ ] T005 Create `main.py` entry point that imports and initializes the CLI shell (skeleton)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Implement adding tasks and listing them.

**Independent Test**: `python main.py add "Task 1"` followed by `python main.py list` shows the task.

### Tests for User Story 1
- [ ] T006 [P] [US1] Write unit tests for `TodoManager.add_task` and `TodoManager.list_tasks` in `tests/test_manager.py`
- [ ] T007 [P] [US1] Write integration tests for CLI `add` and `list` commands in `tests/test_cli.py`

### Implementation for User Story 1
- [ ] T008 [US1] Implement `add_task` in `src/todo/manager.py` (with internal ID counter)
- [ ] T009 [US1] Implement `list_tasks` in `src/todo/manager.py`
- [ ] T010 [US1] Implement `add` command in `src/todo/cli.py` using `argparse`
- [ ] T011 [US1] Implement `list` command in `src/todo/cli.py` with formatted table/list output

**Checkpoint**: US1 fully functional and testable independently.

---

## Phase 4: User Story 2 - Mark Tasks as Complete (Priority: P1)

**Goal**: Allow users to toggle completion status of a task by ID.

**Independent Test**: `python main.py complete 1` changes task 1 status to [X] or "Completed".

### Tests for User Story 2
- [ ] T012 [P] [US2] Write unit tests for `TodoManager.complete_task` in `tests/test_manager.py`
- [ ] T013 [P] [US2] Write integration tests for CLI `complete` command in `tests/test_cli.py`

### Implementation for User Story 2
- [ ] T014 [US2] Implement `complete_task(id)` in `src/todo/manager.py` (return False if ID not found)
- [ ] T015 [US2] Implement `complete` command in `src/todo/cli.py` and link to manager

---

## Phase 5: User Story 3 - Update Task Descriptions (Priority: P2)

**Goal**: Edit the text of an existing task.

**Independent Test**: `python main.py update 1 "Clean room"` changes description of task 1.

### Tests for User Story 3
- [ ] T016 [P] [US3] Write unit tests for `TodoManager.update_task` in `tests/test_manager.py`

### Implementation for User Story 3
- [ ] T017 [US3] Implement `update_task(id, description)` in `src/todo/manager.py`
- [ ] T018 [US3] Implement `update` command in `src/todo/cli.py`

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Remove a task by ID.

**Independent Test**: `python main.py delete 1` removes task 1 from the list output.

### Tests for User Story 4
- [ ] T019 [P] [US4] Write unit tests for `TodoManager.delete_task` in `tests/test_manager.py`

### Implementation for User Story 4
- [ ] T020 [US4] Implement `delete_task(id)` in `src/todo/manager.py`
- [ ] T021 [US4] Implement `delete` command in `src/todo/cli.py`

---

## Phase 7: Polish & Validation

- [ ] T022 [P] Add help text and usage examples to `argparse` configuration
- [ ] T023 Implement error handling for non-integer IDs and empty inputs in CLI
- [ ] T024 Run all tests in `tests/` and ensure 100% pass rate

---

## Dependencies & Execution Order

1. **Setup & Foundational** (T001-T005) must be completed first.
2. **US1 (P1)** is the primary MVP target.
3. **US2 (P1)** can follow or run in parallel with US1 implementation if shell is ready.
4. **US3/US4 (P2)** are enhancements.
5. **Polish** (T022-T024) is the final gate.
