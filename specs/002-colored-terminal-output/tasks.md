# Tasks: Phase I — Colored Terminal Output

**Input**: Design documents from `/specs/002-colored-terminal-output/`
**Prerequisites**: plan.md, spec.md, research.md, contracts/colors.md, quickstart.md

**Tests**: Not requested for this feature (manual testing only per Phase I constraints)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- Files: `src/cli/colors.py` (new), `src/cli/handlers.py` (modify), `src/cli/menu.py` (modify)

---

## Phase 1: Setup (Color Utility Module)

**Purpose**: Create the color utility module that all user stories depend on

- [x] T001 Create color utility module with ANSI constants in src/cli/colors.py
- [x] T002 Implement success() function returning green-wrapped text in src/cli/colors.py
- [x] T003 [P] Implement error() function returning red-wrapped text in src/cli/colors.py
- [x] T004 [P] Implement info() function returning cyan-wrapped text in src/cli/colors.py
- [x] T005 [P] Implement warning() function returning yellow-wrapped text in src/cli/colors.py
- [x] T006 [P] Implement bold() function returning bold-wrapped text in src/cli/colors.py
- [x] T007 [P] Implement pending() function returning yellow-wrapped text in src/cli/colors.py
- [x] T008 [P] Implement completed() function returning green-wrapped text in src/cli/colors.py
- [x] T009 Update src/cli/__init__.py to export color functions

**Checkpoint**: Color utility module ready - user story implementation can now begin

---

## Phase 2: User Story 1 - View Tasks with Color-Coded Status (Priority: P1) 🎯 MVP

**Goal**: Display pending tasks in yellow and completed tasks in green for quick visual identification

**Independent Test**: Add tasks, mark some complete, view list - verify pending appears yellow, completed appears green

### Implementation for User Story 1

- [x] T010 [US1] Import color functions (pending, completed) in src/cli/handlers.py
- [x] T011 [US1] Update view_tasks() to apply pending() color to pending status in src/cli/handlers.py
- [x] T012 [US1] Update view_tasks() to apply completed() color to completed status in src/cli/handlers.py
- [x] T013 [US1] Verify colors don't bleed to subsequent output lines in src/cli/handlers.py

**Checkpoint**: User Story 1 complete - task statuses now display in distinct colors

---

## Phase 3: User Story 2 - Success Messages in Positive Color (Priority: P1)

**Goal**: Display all success messages in green for immediate positive confirmation

**Independent Test**: Add a task and verify success message appears in green

### Implementation for User Story 2

- [x] T014 [US2] Import success() color function in src/cli/handlers.py (if not already)
- [x] T015 [US2] Apply success() to add_task() confirmation message in src/cli/handlers.py
- [x] T016 [P] [US2] Apply success() to update_task() confirmation message in src/cli/handlers.py
- [x] T017 [P] [US2] Apply success() to delete_task() confirmation message in src/cli/handlers.py
- [x] T018 [P] [US2] Apply success() to mark_complete() confirmation message in src/cli/handlers.py

**Checkpoint**: User Story 2 complete - all success messages now appear in green

---

## Phase 4: User Story 3 - Error Messages in Alert Color (Priority: P1)

**Goal**: Display all error messages in red for immediate problem identification

**Independent Test**: Enter invalid task ID and verify error message appears in red

### Implementation for User Story 3

- [x] T019 [US3] Import error() color function in src/cli/handlers.py (if not already)
- [x] T020 [US3] Apply error() to empty description validation message in src/cli/handlers.py
- [x] T021 [P] [US3] Apply error() to invalid task ID validation message in src/cli/handlers.py
- [x] T022 [P] [US3] Apply error() to task not found error message in src/cli/handlers.py
- [x] T023 [P] [US3] Apply error() to non-numeric input validation message in src/cli/handlers.py

**Checkpoint**: User Story 3 complete - all error messages now appear in red

---

## Phase 5: User Story 4 - Informational Messages in Neutral Color (Priority: P2)

**Goal**: Display informational messages in cyan to distinguish from success/error

**Independent Test**: View empty task list and verify "No tasks yet" appears in cyan

### Implementation for User Story 4

- [x] T024 [US4] Import info() color function in src/cli/handlers.py (if not already)
- [x] T025 [US4] Apply info() to "No tasks yet" message in view_tasks() in src/cli/handlers.py
- [x] T026 [US4] Import info() color function in src/cli/menu.py
- [x] T027 [US4] Apply info() to data loss warning message on exit in src/cli/menu.py
- [x] T028 [US4] Apply info() to "Goodbye!" farewell message in src/cli/menu.py

**Checkpoint**: User Story 4 complete - informational messages now appear in cyan

---

## Phase 6: User Story 5 - Menu Display with Visual Hierarchy (Priority: P2)

**Goal**: Make menu header visually distinct with bold formatting

**Independent Test**: Launch application and verify menu header is bold/emphasized

### Implementation for User Story 5

- [x] T029 [US5] Import bold() color function in src/cli/menu.py (if not already)
- [x] T030 [US5] Apply bold() to "TODO APPLICATION" header in display_menu() in src/cli/menu.py
- [x] T031 [US5] Verify menu remains readable with styling applied in src/cli/menu.py

**Checkpoint**: User Story 5 complete - menu header now visually emphasized

---

## Phase 7: Polish & Validation

**Purpose**: Final validation and edge case handling

- [x] T032 Verify graceful fallback on non-color terminal (no crashes)
- [x] T033 Verify all existing functionality works unchanged (add, view, update, delete, complete)
- [x] T034 Run manual testing checklist from quickstart.md
- [x] T035 Verify colors work on Windows Terminal
- [x] T036 Verify no color bleeding between messages

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **User Story 1 (Phase 2)**: Depends on Setup completion
- **User Story 2 (Phase 3)**: Depends on Setup completion (parallel with US1)
- **User Story 3 (Phase 4)**: Depends on Setup completion (parallel with US1, US2)
- **User Story 4 (Phase 5)**: Depends on Setup completion (parallel with P1 stories)
- **User Story 5 (Phase 6)**: Depends on Setup completion (parallel with all other stories)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Setup - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Setup - No dependencies on other stories
- **User Story 3 (P1)**: Can start after Setup - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Setup - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Setup - No dependencies on other stories

All user stories modify different aspects of the same files but target different functions/messages, so they can be implemented sequentially without conflicts.

### Parallel Opportunities

- T003-T008: All color function implementations can run in parallel
- T016-T018: Success message applications can run in parallel
- T021-T023: Error message applications can run in parallel
- User stories can theoretically run in parallel after Setup, but since they modify the same files, sequential execution is recommended

---

## Parallel Example: Setup Phase

```bash
# Launch all color function implementations together:
Task: "Implement error() function returning red-wrapped text in src/cli/colors.py"
Task: "Implement info() function returning cyan-wrapped text in src/cli/colors.py"
Task: "Implement warning() function returning yellow-wrapped text in src/cli/colors.py"
Task: "Implement bold() function returning bold-wrapped text in src/cli/colors.py"
Task: "Implement pending() function returning yellow-wrapped text in src/cli/colors.py"
Task: "Implement completed() function returning green-wrapped text in src/cli/colors.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (color utility module)
2. Complete Phase 2: User Story 1 (task status colors)
3. **STOP and VALIDATE**: Test pending=yellow, completed=green
4. Continue with remaining stories

### Incremental Delivery

1. Setup → Color module ready
2. Add US1 (status colors) → Test → Core value delivered (MVP!)
3. Add US2 (success green) → Test → Better feedback
4. Add US3 (error red) → Test → Clear error visibility
5. Add US4 (info cyan) → Test → Message distinction
6. Add US5 (menu bold) → Test → Professional appearance
7. Polish → Full validation

### Recommended Order

Since all user stories modify `src/cli/handlers.py` and `src/cli/menu.py`, implement in priority order:
1. Setup (T001-T009)
2. US1: Task status colors (T010-T013)
3. US2: Success messages (T014-T018)
4. US3: Error messages (T019-T023)
5. US4: Info messages (T024-T028)
6. US5: Menu styling (T029-T031)
7. Polish (T032-T036)

---

## Summary

| Phase | Description | Task Count |
|-------|-------------|------------|
| Phase 1 | Setup | 9 tasks |
| Phase 2 | US1 - Task Status Colors | 4 tasks |
| Phase 3 | US2 - Success Messages | 5 tasks |
| Phase 4 | US3 - Error Messages | 5 tasks |
| Phase 5 | US4 - Info Messages | 5 tasks |
| Phase 6 | US5 - Menu Styling | 3 tasks |
| Phase 7 | Polish | 5 tasks |
| **Total** | | **36 tasks** |

---

## Notes

- [P] tasks = different files or independent within same file
- [Story] label maps task to specific user story for traceability
- No automated tests per Phase I constraints (manual testing only)
- All colors use ANSI escape codes - no external dependencies
- Graceful fallback: colors simply don't render on unsupported terminals
