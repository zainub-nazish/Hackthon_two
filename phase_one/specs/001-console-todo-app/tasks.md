# Tasks: Phase I — In-Memory Console-Based Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/task-manager.md

**Tests**: Not included (manual testing only per Phase I specification)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- Structure per plan.md: `src/models/`, `src/services/`, `src/cli/`

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Initialize Python project structure and UV configuration

- [x] T001 Create pyproject.toml with UV configuration for Python 3.13+ at repository root
- [x] T002 [P] Create src/__init__.py package marker
- [x] T003 [P] Create src/models/__init__.py package marker
- [x] T004 [P] Create src/services/__init__.py package marker
- [x] T005 [P] Create src/cli/__init__.py package marker

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Core Components)

**Purpose**: Task entity and TaskManager service that ALL user stories depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create Task dataclass with id, description, status fields in src/models/task.py
- [x] T007 Create TaskManager class with __init__, _tasks dict, _next_id counter in src/services/task_manager.py
- [x] T008 Implement TaskManager.add() method per contract in src/services/task_manager.py
- [x] T009 Implement TaskManager.get_all() method per contract in src/services/task_manager.py
- [x] T010 Implement TaskManager.get() method per contract in src/services/task_manager.py
- [x] T011 Implement TaskManager.update() method per contract in src/services/task_manager.py
- [x] T012 Implement TaskManager.delete() method per contract in src/services/task_manager.py
- [x] T013 Implement TaskManager.complete() method per contract in src/services/task_manager.py
- [x] T014 Implement TaskManager.count() method per contract in src/services/task_manager.py
- [x] T015 Create display_menu() function in src/cli/menu.py
- [x] T016 Create menu run() loop skeleton with match-case dispatch in src/cli/menu.py

**Checkpoint**: Foundation ready - TaskManager operational, menu structure in place

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1)

**Goal**: Enable users to add tasks with descriptions and receive unique IDs

**Independent Test**: Run app → Select "Add task" → Enter description → Verify confirmation with ID displayed

### Implementation for User Story 1

- [x] T017 [US1] Implement add_task() handler with input validation in src/cli/handlers.py
- [x] T018 [US1] Implement description validation (empty check, 500 char limit) in src/cli/handlers.py
- [x] T019 [US1] Wire menu option 1 to add_task handler in src/cli/menu.py
- [x] T020 [US1] Display success message with assigned task ID per message templates

**Checkpoint**: User Story 1 complete - can add tasks with validation

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to see all tasks with their status and IDs

**Independent Test**: Add tasks via US1 → Select "View all" → Verify all tasks displayed with correct format

### Implementation for User Story 2

- [x] T021 [US2] Implement view_tasks() handler in src/cli/handlers.py
- [x] T022 [US2] Format task list output per message templates (ID, description, status) in src/cli/handlers.py
- [x] T023 [US2] Handle empty list case with "No tasks yet" message in src/cli/handlers.py
- [x] T024 [US2] Wire menu option 2 to view_tasks handler in src/cli/menu.py

**Checkpoint**: User Stories 1 & 2 complete - MVP for adding and viewing tasks

---

## Phase 5: User Story 6 - Exit Application (Priority: P1)

**Goal**: Enable users to exit the application gracefully with data loss warning

**Independent Test**: Run app → Select "Exit" → Verify farewell message and clean termination

### Implementation for User Story 6

- [x] T025 [US6] Implement exit handling with farewell message in src/cli/menu.py
- [x] T026 [US6] Add data loss reminder message before exit in src/cli/menu.py

**Checkpoint**: Core P1 stories complete (Add, View, Exit) - basic MVP functional

---

## Phase 6: User Story 3 - Mark Task as Complete (Priority: P2)

**Goal**: Enable users to mark tasks as complete by ID

**Independent Test**: Add task → Mark complete by ID → View tasks → Verify status shows "completed"

### Implementation for User Story 3

- [x] T027 [US3] Implement complete_task() handler in src/cli/handlers.py
- [x] T028 [US3] Implement ID validation helper (numeric check, existence check) in src/cli/handlers.py
- [x] T029 [US3] Handle already-completed case with appropriate message in src/cli/handlers.py
- [x] T030 [US3] Wire menu option 3 to complete_task handler in src/cli/menu.py

**Checkpoint**: User Story 3 complete - full task lifecycle available

---

## Phase 7: User Story 4 - Update a Task Description (Priority: P3)

**Goal**: Enable users to modify task descriptions

**Independent Test**: Add task → Update description → View tasks → Verify description changed

### Implementation for User Story 4

- [x] T031 [US4] Implement update_task() handler in src/cli/handlers.py
- [x] T032 [US4] Reuse ID validation from US3, add new description validation in src/cli/handlers.py
- [x] T033 [US4] Wire menu option 4 to update_task handler in src/cli/menu.py

**Checkpoint**: User Story 4 complete - task descriptions editable

---

## Phase 8: User Story 5 - Delete a Task (Priority: P3)

**Goal**: Enable users to remove tasks from the list

**Independent Test**: Add tasks → Delete by ID → View tasks → Verify task removed

### Implementation for User Story 5

- [x] T034 [US5] Implement delete_task() handler in src/cli/handlers.py
- [x] T035 [US5] Reuse ID validation, display confirmation on delete in src/cli/handlers.py
- [x] T036 [US5] Wire menu option 5 to delete_task handler in src/cli/menu.py

**Checkpoint**: User Story 5 complete - full CRUD operations available

---

## Phase 9: Polish & Integration

**Purpose**: Final integration, invalid option handling, entry point

- [x] T037 Create application entry point in src/main.py
- [x] T038 Handle invalid menu option with "Invalid option. Please choose 1-6." in src/cli/menu.py
- [x] T039 Verify all handlers imported correctly in src/cli/__init__.py
- [x] T040 Run quickstart.md manual testing checklist validation

**Checkpoint**: Application complete and validated

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: No dependencies - can start immediately
- **Phase 2 (Foundational)**: Depends on Phase 1 - BLOCKS all user stories
- **Phases 3-8 (User Stories)**: All depend on Phase 2 completion
- **Phase 9 (Polish)**: Depends on all user stories being complete

### User Story Dependencies

| Story | Priority | Can Start After | Depends On Stories |
|-------|----------|-----------------|-------------------|
| US1 (Add) | P1 | Phase 2 | None |
| US2 (View) | P1 | Phase 2 | None (uses US1 for test data) |
| US6 (Exit) | P1 | Phase 2 | None |
| US3 (Complete) | P2 | Phase 2 | None (uses US1 for test data) |
| US4 (Update) | P3 | Phase 2 | None (reuses US3 validation) |
| US5 (Delete) | P3 | Phase 2 | None (reuses US3 validation) |

### Within Each User Story

1. Handler implementation
2. Validation logic (may reuse from earlier stories)
3. Wire to menu
4. Verify with checkpoint

### Parallel Opportunities

**Phase 1 (Setup):**
```
T002, T003, T004, T005 can run in parallel (different __init__.py files)
```

**Phase 2 (Foundational):**
```
T006 (Task model) must complete before T007-T014 (TaskManager uses Task)
T007-T014 must be sequential (TaskManager methods depend on class structure)
T015, T016 can run in parallel with T007-T014 (different files)
```

**User Stories (after Phase 2):**
```
All user stories can technically start in parallel since they operate on different handler functions
However, recommended sequential order: US1 → US2 → US6 → US3 → US4 → US5
This allows validation code reuse (US3 → US4 → US5)
```

---

## Implementation Strategy

### MVP First (P1 Stories Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add)
4. Complete Phase 4: User Story 2 (View)
5. Complete Phase 5: User Story 6 (Exit)
6. **STOP and VALIDATE**: Test basic workflow (add → view → exit)
7. Deploy/demo if ready - MVP achieved!

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add US1 (Add) → Test → First increment
3. Add US2 (View) → Test → Can see what was added
4. Add US6 (Exit) → Test → Basic MVP complete!
5. Add US3 (Complete) → Test → Task lifecycle
6. Add US4 (Update) → Test → Edit capability
7. Add US5 (Delete) → Test → Full CRUD
8. Polish → Final validation

### Single Developer Strategy

Execute phases sequentially in order. After Phase 2, test TaskManager methods manually before proceeding to user stories.

---

## Summary

| Phase | Tasks | Parallel Tasks | Purpose |
|-------|-------|----------------|---------|
| 1: Setup | 5 | 4 | Project structure |
| 2: Foundational | 11 | 2 | Core components |
| 3: US1 (Add) | 4 | 0 | P1 - Add tasks |
| 4: US2 (View) | 4 | 0 | P1 - View tasks |
| 5: US6 (Exit) | 2 | 0 | P1 - Exit app |
| 6: US3 (Complete) | 4 | 0 | P2 - Mark complete |
| 7: US4 (Update) | 3 | 0 | P3 - Update tasks |
| 8: US5 (Delete) | 3 | 0 | P3 - Delete tasks |
| 9: Polish | 4 | 0 | Integration |
| **Total** | **40** | **6** | |

**MVP Scope**: Phases 1-5 (26 tasks) delivers Add, View, Exit functionality
**Full Scope**: All 9 phases (40 tasks) delivers complete todo application

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [USn] label maps task to specific user story for traceability
- Each user story is independently testable after completion
- Manual testing only (no automated test tasks per Phase I constraint)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
