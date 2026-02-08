---
description: "Task list for console todo application implementation"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification indicates that proper test coverage is important for quality, so test tasks are included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below follow plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/ and tests/
- [X] T002 Initialize Python 3.13+ project with pyproject.toml and uv dependencies
- [X] T003 [P] Create directory structure: src/models/, src/services/, src/cli/

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Create TodoItem data model in src/models/todo.py
- [X] T005 [P] Create TodoList collection model in src/models/todo.py
- [X] T006 [P] Create TodoService with basic CRUD operations in src/services/todo_service.py
- [X] T007 [P] Create console UI structure in src/cli/console_ui.py
- [X] T008 Create main application entry point in src/main.py
- [X] T009 Setup test infrastructure with pytest in pyproject.toml

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to the in-memory list via console commands

**Independent Test**: The application can accept new todo items via console input and maintain them in memory, demonstrating the core value proposition of a todo list.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Contract test for add_todo method in tests/contract/test_todo_contracts.py
- [X] T011 [P] [US1] Unit test for TodoItem creation in tests/unit/models/test_todo.py
- [X] T012 [P] [US1] Unit test for TodoService.add_todo in tests/unit/services/test_todo_service.py
- [X] T013 [P] [US1] Integration test for add command in tests/integration/test_cli_integration.py

### Implementation for User Story 1

- [X] T014 [P] [US1] Implement TodoItem __init__ with validation in src/models/todo.py
- [X] T015 [US1] Implement TodoService.add_todo method in src/services/todo_service.py
- [X] T016 [US1] Implement add command in ConsoleUI in src/cli/console_ui.py
- [X] T017 [US1] Connect add command to TodoService in src/main.py
- [X] T018 [US1] Add input validation for empty descriptions in src/cli/console_ui.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todo Items (Priority: P1)

**Goal**: Allow users to view all todo items currently in their list with clear completion status display

**Independent Test**: The application can display all existing todo items in a clear, readable format showing their status.

### Tests for User Story 2 ⚠️

- [X] T019 [P] [US2] Contract test for get_all_todos method in tests/contract/test_todo_contracts.py
- [X] T020 [P] [US2] Unit test for TodoService.get_all_todos in tests/unit/services/test_todo_service.py
- [X] T021 [P] [US2] Integration test for view command in tests/integration/test_cli_integration.py

### Implementation for User Story 2

- [X] T022 [P] [US2] Implement TodoService.get_all_todos method in src/services/todo_service.py
- [X] T023 [P] [US2] Implement TodoService.get_pending_todos method in src/services/todo_service.py
- [X] T024 [US2] Implement TodoService.get_completed_todos method in src/services/todo_service.py
- [X] T025 [US2] Implement view command in ConsoleUI in src/cli/console_ui.py
- [X] T026 [US2] Connect view command to TodoService in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo as Complete (Priority: P2)

**Goal**: Enable users to mark specific todo items as completed to track progress

**Independent Test**: The application can update the completion status of a specific todo item and reflect this change when viewing the list.

### Tests for User Story 3 ⚠️

- [X] T027 [P] [US3] Contract test for mark_todo_completed method in tests/contract/test_todo_contracts.py
- [X] T028 [P] [US3] Unit test for TodoService.mark_todo_completed in tests/unit/services/test_todo_service.py
- [X] T029 [P] [US3] Integration test for complete command in tests/integration/test_cli_integration.py

### Implementation for User Story 3

- [X] T030 [P] [US3] Implement TodoService.mark_todo_completed method in src/services/todo_service.py
- [X] T031 [US3] Implement complete command in ConsoleUI in src/cli/console_ui.py
- [X] T032 [US3] Add error handling for invalid IDs in src/services/todo_service.py
- [X] T033 [US3] Connect complete command to TodoService in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Todo Description (Priority: P2)

**Goal**: Allow users to modify the description of existing todo items without recreating them

**Independent Test**: The application can update the text description of a specific todo item based on user input.

### Tests for User Story 4 ⚠️

- [X] T034 [P] [US4] Contract test for update_todo method in tests/contract/test_todo_contracts.py
- [X] T035 [P] [US4] Unit test for TodoService.update_todo in tests/unit/services/test_todo_service.py
- [X] T036 [P] [US4] Integration test for update command in tests/integration/test_cli_integration.py

### Implementation for User Story 4

- [X] T037 [P] [US4] Implement TodoService.update_todo method in src/services/todo_service.py
- [X] T038 [US4] Implement update command in ConsoleUI in src/cli/console_ui.py
- [X] T039 [US4] Add validation for new description in src/models/todo.py
- [X] T040 [US4] Connect update command to TodoService in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete Todo Item (Priority: P2)

**Goal**: Enable users to remove todo items from their list when completed or irrelevant

**Independent Test**: The application can remove a specific todo item from the in-memory list upon user request.

### Tests for User Story 5 ⚠️

- [X] T041 [P] [US5] Contract test for delete_todo method in tests/contract/test_todo_contracts.py
- [X] T042 [P] [US5] Unit test for TodoService.delete_todo in tests/unit/services/test_todo_service.py
- [X] T043 [P] [US5] Integration test for delete command in tests/integration/test_cli_integration.py

### Implementation for User Story 5

- [X] T044 [P] [US5] Implement TodoService.delete_todo method in src/services/todo_service.py
- [X] T045 [US5] Implement delete command in ConsoleUI in src/cli/console_ui.py
- [X] T046 [US5] Add safety checks and confirmation for delete in src/cli/console_ui.py
- [X] T047 [US5] Connect delete command to TodoService in src/main.py

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T048 [P] Add comprehensive error handling across all commands in src/cli/console_ui.py
- [X] T049 [P] Improve console UI with clear prompts and feedback in src/cli/console_ui.py
- [X] T050 [P] Add command help functionality in src/cli/console_ui.py
- [X] T051 [P] Add additional unit tests for edge cases in tests/unit/
- [X] T052 [P] Add comprehensive integration tests in tests/integration/
- [X] T053 [P] Update documentation in README.md
- [X] T054 Run quickstart validation with all commands

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Contract test for add_todo method in tests/contract/test_todo_contracts.py"
Task: "Unit test for TodoItem creation in tests/unit/models/test_todo.py"
Task: "Unit test for TodoService.add_todo in tests/unit/services/test_todo_service.py"
Task: "Integration test for add command in tests/integration/test_cli_integration.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Implement TodoItem __init__ with validation in src/models/todo.py"
Task: "Implement TodoService.add_todo method in src/services/todo_service.py"
Task: "Implement add command in ConsoleUI in src/cli/console_ui.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence