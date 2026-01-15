# Tasks: Phase I Todo Console App

**Input**: Design documents from `/specs-history/`
**Prerequisites**: phase1-plan.md (required), specs-history/*.md (required for user stories), data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/todo_app/
- [x] T002 Initialize Python 3.13+ project with UV dependencies in pyproject.toml
- [x] T003 [P] Configure linting and formatting tools (black, ruff)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create Task model in src/todo_app/models.py
- [x] T005 [P] Set up in-memory storage in src/todo_app/storage.py
- [x] T006 Create base command functions skeleton in src/todo_app/commands.py
- [ ] T007 Configure error handling and input validation utilities

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Task Model (Priority: P1) 🎯 MVP

**Goal**: Define the Task dataclass with id, title, description, and status properties

**Independent Test**: Can instantiate Task objects with required properties and verify their types

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [ ] T008 [P] [US1] Unit test for Task model in tests/unit/test_models.py
- [ ] T009 [P] [US1] Property validation test in tests/unit/test_models.py

### Implementation for User Story 1

- [x] T010 [P] [US1] Create Task model in src/todo_app/models.py
- [x] T011 [US1] Define Task properties: id (int), title (str), description (str | None), status (str = 'pending')

**Checkpoint**: At this point, Task model should be fully functional and testable independently

---

## Phase 4: User Story 2 - In-Memory Storage (Priority: P2)

**Goal**: Implement global tasks list and storage operations for the application

**Independent Test**: Can add, retrieve, and manipulate tasks in the in-memory storage

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T012 [P] [US2] Unit test for storage operations in tests/unit/test_storage.py

### Implementation for User Story 2

- [x] T013 [P] [US2] Create global tasks list in src/todo_app/storage.py
- [x] T014 [US2] Implement get_task_by_id function in src/todo_app/storage.py
- [ ] T015 [US2] Add helper functions for storage operations in src/todo_app/storage.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Add Task (Priority: P3)

**Goal**: Implement function to add new tasks with title and description

**Independent Test**: Can add tasks to the storage and verify they appear in the task list

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T016 [P] [US3] Unit test for add_task function in tests/unit/test_commands.py

### Implementation for User Story 3

- [x] T017 [P] [US3] Create add_task function in src/todo_app/commands.py
- [x] T018 [US3] Implement add_task with parameters: title (str), description (str | None = None)
- [x] T019 [US3] Return Task object from add_task function

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - View Tasks (Priority: P4)

**Goal**: Implement function to display all tasks with ID, title, and status

**Independent Test**: Can view all tasks in the storage with proper formatting

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T020 [P] [US4] Unit test for view_tasks function in tests/unit/test_commands.py

### Implementation for User Story 4

- [x] T021 [P] [US4] Create view_tasks function in src/todo_app/commands.py
- [x] T022 [US4] Implement view_tasks to print all tasks with ID, title, and status

**Checkpoint**: At this point, User Stories 1-4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: Implement function to remove tasks by ID

**Independent Test**: Can delete tasks by ID and verify they no longer appear in the task list

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T023 [P] [US5] Unit test for delete_task function in tests/unit/test_commands.py

### Implementation for User Story 5

- [x] T024 [P] [US5] Create delete_task function in src/todo_app/commands.py
- [x] T025 [US5] Implement delete_task with parameter: task_id (int)
- [x] T026 [US5] Return boolean success/failure from delete_task function

**Checkpoint**: At this point, User Stories 1-5 should all work independently

---

## Phase 8: User Story 6 - Update Task (Priority: P6)

**Goal**: Implement function to modify task details

**Independent Test**: Can update task properties and verify changes are reflected

### Tests for User Story 6 (OPTIONAL - only if tests requested) ⚠️

- [ ] T027 [P] [US6] Unit test for update_task function in tests/unit/test_commands.py

### Implementation for User Story 6

- [x] T028 [P] [US6] Create update_task function in src/todo_app/commands.py
- [x] T029 [US6] Implement update_task with parameters: task_id (int), title (str | None = None), description (str | None = None)
- [x] T030 [US6] Return boolean success/failure from update_task function

**Checkpoint**: At this point, User Stories 1-6 should all work independently

---

## Phase 9: User Story 7 - Mark as Complete (Priority: P7)

**Goal**: Implement function to toggle task completion status

**Independent Test**: Can mark tasks as complete/incomplete and verify status changes

### Tests for User Story 7 (OPTIONAL - only if tests requested) ⚠️

- [ ] T031 [P] [US7] Unit test for mark_complete function in tests/unit/test_commands.py

### Implementation for User Story 7

- [x] T032 [P] [US7] Create mark_complete function in src/todo_app/commands.py
- [x] T033 [US7] Implement mark_complete with parameters: task_id (int), completed (bool = True)
- [x] T034 [US7] Return boolean success/failure from mark_complete function

**Checkpoint**: At this point, User Stories 1-7 should all work independently

---

## Phase 10: User Story 8 - Show Help (Priority: P8)

**Goal**: Implement function to display command help information

**Independent Test**: Can show help information with all available commands

### Tests for User Story 8 (OPTIONAL - only if tests requested) ⚠️

- [ ] T035 [P] [US8] Unit test for show_help function in tests/unit/test_commands.py

### Implementation for User Story 8

- [x] T036 [P] [US8] Create show_help function in src/todo_app/commands.py
- [x] T037 [US8] Implement show_help to print command list with descriptions

**Checkpoint**: At this point, User Stories 1-8 should all work independently

---

## Phase 11: User Story 9 - Main CLI Menu & Application Loop (Priority: P9)

**Goal**: Implement the main application loop with menu and command processing

**Independent Test**: Can run the full application with menu navigation and all commands

### Tests for User Story 9 (OPTIONAL - only if tests requested) ⚠️

- [ ] T038 [P] [US9] Integration test for main application loop in tests/integration/test_main.py

### Implementation for User Story 9

- [x] T039 [P] [US9] Create main.py file in src/todo_app/main.py
- [x] T040 [US9] Implement main function with while True loop in src/todo_app/main.py
- [x] T041 [US9] Add menu display with exact text in src/todo_app/main.py
- [x] T042 [US9] Implement input processing for numeric and short commands in src/todo_app/main.py
- [x] T043 [US9] Add command mapping to functions in src/todo_app/main.py
- [x] T044 [US9] Implement screen clearing functionality in src/todo_app/main.py
- [x] T045 [US9] Add pause after each command execution in src/todo_app/main.py
- [x] T046 [US9] Add error handling for invalid input in src/todo_app/main.py
- [x] T047 [US9] Implement clean exit functionality in src/todo_app/main.py

**Checkpoint**: At this point, all user stories should be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T048 [P] Documentation updates in README.md
- [x] T049 Code cleanup and refactoring
- [x] T050 Performance optimization across all stories
- [x] T051 [P] Additional unit tests (if requested) in tests/unit/
- [x] T052 Security hardening
- [x] T053 Run quickstart.md validation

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 and US2
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Depends on US1 and US2
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Depends on US1 and US2
- **User Story 6 (P6)**: Can start after Foundational (Phase 2) - Depends on US1 and US2
- **User Story 7 (P7)**: Can start after Foundational (Phase 2) - Depends on US1 and US2
- **User Story 8 (P8)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 9 (P9)**: Can start after Foundational (Phase 2) - Depends on all previous stories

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
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model in tests/unit/test_models.py"
Task: "Property validation test in tests/unit/test_models.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in src/todo_app/models.py"
Task: "Define Task properties: id (int), title (str), description (str | None), status (str = 'pending')"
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 3 (Add Task)
   - Developer B: User Story 4 (View Tasks)
   - Developer C: User Story 5 (Delete Task)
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