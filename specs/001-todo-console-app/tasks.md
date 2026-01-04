# Tasks: In-Memory Todo Console Application

**Input**: Design documents from `specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-interface.md

**Tests**: No automated tests for Phase I - manual console testing only

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths assume single project structure per plan.md

## Phase 1: Setup

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure (src/, tests/, specs/)
- [ ] T002 Initialize Python project with pyproject.toml for Python 3.13+
- [ ] T003 [P] Create .gitignore file with Python standard ignores
- [ ] T004 [P] Create README.md with project overview and setup instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T005 [P] Create src/models/__init__.py
- [ ] T006 [P] Create src/services/__init__.py
- [ ] T007 [P] Create src/repository/__init__.py
- [ ] T008 [P] Create src/cli/__init__.py
- [ ] T009 [P] Create src/utils/__init__.py
- [ ] T010 Implement Task model class in src/models/task.py with id, title, completed attributes
- [ ] T011 Implement TodoRepository class in src/repository/todo_repository.py with list-based storage
- [ ] T012 Implement get_next_id() method in src/repository/todo_repository.py for sequential ID generation
- [ ] T013 Implement add(task) method in src/repository/todo_repository.py
- [ ] T014 Implement get_all() method in src/repository/todo_repository.py
- [ ] T015 Implement get_by_id(task_id) method in src/repository/todo_repository.py
- [ ] T016 Implement TodoService class in src/services/todo_service.py with repository dependency
- [ ] T017 Implement input validation utilities in src/cli/validators.py (validate_title, validate_id)
- [ ] T018 Implement message formatting utilities in src/utils/messages.py (success, error, info messages)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks and view all tasks in a list

**Independent Test**: Launch app, add 3 tasks with different titles, view list, verify all appear with IDs 1-3 and "Pending" status

### Implementation for User Story 1

- [ ] T019 [US1] Implement create_task(title) method in src/services/todo_service.py with title validation
- [ ] T020 [US1] Implement get_all_tasks() method in src/services/todo_service.py
- [ ] T021 [US1] Implement display_menu() function in src/cli/menu.py showing 6 menu options
- [ ] T022 [US1] Implement get_menu_choice() function in src/cli/menu.py with input validation (1-6)
- [ ] T023 [US1] Implement handle_add_task() function in src/cli/menu.py prompting for title and calling service
- [ ] T024 [US1] Implement handle_view_tasks() function in src/cli/menu.py displaying formatted task list
- [ ] T025 [US1] Implement format_task_list() function in src/cli/menu.py with table formatting per CLI contract
- [ ] T026 [US1] Implement main CLI loop in main.py orchestrating menu display and command routing
- [ ] T027 [US1] Add empty list message "No tasks found" in handle_view_tasks() when task list is empty
- [ ] T028 [US1] Add task summary line "Total: X tasks (Y completed, Z pending)" in handle_view_tasks()

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 5 - Exit Application (Priority: P1)

**Goal**: Allow users to exit the application cleanly with farewell message

**Independent Test**: Launch app, select option 6, verify farewell message displays and app terminates

### Implementation for User Story 5

- [ ] T029 [US5] Implement handle_exit() function in src/cli/menu.py displaying farewell message per CLI contract
- [ ] T030 [US5] Add exit condition to main loop in main.py when choice is 6
- [ ] T031 [US5] Add data loss reminder in farewell message per CLI contract

**Checkpoint**: User Stories 1 and 5 complete - basic MVP functional (add, view, exit)

---

## Phase 5: User Story 2 - Mark Tasks Complete (Priority: P2)

**Goal**: Allow users to mark tasks as completed and track progress

**Independent Test**: Add 3 tasks, mark task ID 2 as complete, view list, verify task 2 shows "Completed" and others show "Pending"

### Implementation for User Story 2

- [ ] T032 [US2] Implement update(task_id, title) method in src/repository/todo_repository.py
- [ ] T033 [US2] Implement mark_complete(task_id) method in src/repository/todo_repository.py
- [ ] T034 [US2] Implement complete_task(task_id) method in src/services/todo_service.py with ID validation
- [ ] T035 [US2] Add idempotent check in complete_task() to detect already-completed tasks
- [ ] T036 [US2] Implement handle_complete_task() function in src/cli/menu.py prompting for ID
- [ ] T037 [US2] Add success message "✓ Task marked as complete!" in handle_complete_task()
- [ ] T038 [US2] Add info message "ℹ Task is already marked as complete." for idempotent case
- [ ] T039 [US2] Add error handling for non-existent task ID with message "✗ Error: Task with ID {id} not found."

**Checkpoint**: User Stories 1, 2, and 5 complete - core workflow functional (add, view, complete, exit)

---

## Phase 6: User Story 3 - Update Task Titles (Priority: P3)

**Goal**: Allow users to edit task titles to correct mistakes or refine descriptions

**Independent Test**: Add task "Buy milk", update to "Buy milk and bread", verify title changed and ID/completion status unchanged

### Implementation for User Story 3

- [ ] T040 [US3] Implement update_task(task_id, new_title) method in src/services/todo_service.py with validation
- [ ] T041 [US3] Implement handle_update_task() function in src/cli/menu.py prompting for ID and new title
- [ ] T042 [US3] Add success message "✓ Task updated successfully!" with updated task details
- [ ] T043 [US3] Add error handling for non-existent task ID with message "✗ Error: Task with ID {id} not found."
- [ ] T044 [US3] Add error handling for empty new title with message "✗ Error: Task title cannot be empty."

**Checkpoint**: User Stories 1, 2, 3, and 5 complete - edit functionality available

---

## Phase 7: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Allow users to remove tasks from the list

**Independent Test**: Add 3 tasks, delete task ID 2, view list, verify only tasks 1 and 3 remain

### Implementation for User Story 4

- [ ] T045 [US4] Implement delete(task_id) method in src/repository/todo_repository.py
- [ ] T046 [US4] Implement delete_task(task_id) method in src/services/todo_service.py with ID validation
- [ ] T047 [US4] Implement handle_delete_task() function in src/cli/menu.py prompting for ID
- [ ] T048 [US4] Add success message "✓ Task deleted successfully!" with deleted task details
- [ ] T049 [US4] Add error handling for non-existent task ID with message "✗ Error: Task with ID {id} not found."

**Checkpoint**: All user stories complete - full CRUD functionality operational

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T050 [P] Add comprehensive error handling wrapper in main.py to catch unexpected exceptions
- [ ] T051 [P] Add input validation for invalid menu choices with message "✗ Invalid choice. Please enter a number between 1 and 6."
- [ ] T052 [P] Add input validation for non-numeric task IDs with message "✗ Error: Task ID must be a number."
- [ ] T053 [P] Verify PEP 8 naming conventions across all modules
- [ ] T054 [P] Remove any unused imports or dead code
- [ ] T055 Create manual test plan in tests/manual_test_plan.md with happy path and edge case scenarios
- [ ] T056 Perform manual testing: Happy path (all operations with valid inputs)
- [ ] T057 Perform manual testing: Edge cases (empty list, invalid IDs, empty titles, non-numeric input)
- [ ] T058 Perform manual testing: Error recovery (verify app doesn't crash, returns to menu)
- [ ] T059 Perform manual testing: Performance (verify operations complete in required time)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Builds on US1 but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Builds on US1 but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Builds on US1 but independently testable

### Within Each User Story

- Foundational tasks (T005-T018) must complete before any user story tasks
- Within Foundational: All tasks marked [P] can run in parallel
- Within user stories: Tasks proceed sequentially (repository → service → CLI)
- Story complete before moving to next priority

### Parallel Opportunities

- **Setup Phase**: T003 and T004 can run in parallel
- **Foundational Phase**: T005-T009 (all __init__.py files) can run in parallel
- **After Foundational Complete**: All user story phases can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Stories 1 and 5 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add and View)
4. Complete Phase 4: User Story 5 (Exit)
5. **STOP and VALIDATE**: Test US1 and US5 independently
6. Deploy/demo if ready

**MVP Scope**: 30 tasks (T001-T031)
**MVP Features**: Add tasks, View tasks, Exit application
**MVP Test**: User can manage a simple todo list for a single session

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready (T001-T018)
2. Add User Story 1 + 5 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Complete Polish → Final testing → Deploy/Demo
7. Each story adds value without breaking previous stories

### Sequential Strategy (Recommended for Solo Development)

1. Complete phases in order: Setup → Foundational → US1 → US5 → US2 → US3 → US4 → Polish
2. Test after each user story completion
3. Commit after each completed story
4. MVP delivered at US1 + US5 completion

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- No automated tests - manual console testing only for Phase I
- Commit after each user story completion or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Summary

**Total Tasks**: 59
- **Phase 1 (Setup)**: 4 tasks
- **Phase 2 (Foundational)**: 14 tasks (CRITICAL - blocks all stories)
- **Phase 3 (US1 - Add/View)**: 10 tasks
- **Phase 4 (US5 - Exit)**: 3 tasks
- **Phase 5 (US2 - Complete)**: 8 tasks
- **Phase 6 (US3 - Update)**: 5 tasks
- **Phase 7 (US4 - Delete)**: 5 tasks
- **Phase 8 (Polish)**: 10 tasks

**Parallel Opportunities**: 13 tasks marked [P]

**MVP Scope** (US1 + US5): 31 tasks (T001-T031)

**Critical Path**: Setup → Foundational → User Stories (any order) → Polish

**Independent Test Criteria**:
- US1: Add 3 tasks, view list, verify all present
- US5: Select exit, verify farewell and termination
- US2: Mark task complete, verify status change
- US3: Update task title, verify change preserved
- US4: Delete task, verify removal
