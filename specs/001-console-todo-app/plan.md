# Implementation Plan: Phase I — In-Memory Console-Based Todo Application

**Branch**: `001-console-todo-app` | **Date**: 2026-01-01 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a Python 3.13+ command-line todo application with in-memory storage demonstrating clean architecture and spec-driven development. The application provides five core operations (add, view, update, delete, complete) via a menu-driven console interface, with clear separation between domain models, business logic, and CLI interaction layers.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (Python list/dict)
**Testing**: Manual testing only (Phase I constraint)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project
**Performance Goals**: Instant response (<100ms for all operations)
**Constraints**: No persistence, no external dependencies, no GUI
**Scale/Scope**: Single user, single session, <1000 tasks

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

The constitution template is unpopulated. For Phase I, we establish baseline principles:

| Principle | Status | Notes |
|-----------|--------|-------|
| Separation of Concerns | PASS | Three-layer architecture (model, service, CLI) |
| Single Responsibility | PASS | Each module has one clear purpose |
| Simplicity (YAGNI) | PASS | No over-engineering; minimal viable implementation |
| No External Dependencies | PASS | Standard library only |
| In-Memory Only | PASS | No persistence mechanisms |

**Gate Status**: PASS - Proceed to Phase 0

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (internal API contracts)
│   └── task-manager.md  # TaskManager service contract
├── checklists/          # Quality validation
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── main.py              # Application entry point
├── models/
│   ├── __init__.py
│   └── task.py          # Task entity
├── services/
│   ├── __init__.py
│   └── task_manager.py  # Business logic layer
└── cli/
    ├── __init__.py
    ├── menu.py          # Menu display and routing
    └── handlers.py      # Command handlers (add, view, update, delete, complete)

pyproject.toml           # UV project configuration
```

**Structure Decision**: Single project structure selected. This is a simple console application with no frontend/backend split or mobile components. The three-layer architecture (models → services → cli) provides sufficient separation of concerns.

## Complexity Tracking

No violations to justify. The design follows minimal complexity principles:
- Single entry point
- No abstractions beyond necessary layers
- No configuration system
- No logging framework
- No error recovery beyond user feedback

## Architecture Overview

### Layer Responsibilities

```text
┌─────────────────────────────────────────────────────────────┐
│                      CLI Layer (cli/)                       │
│  - Display menu options                                     │
│  - Capture user input                                       │
│  - Validate input format                                    │
│  - Format output for display                                │
│  - Route commands to TaskManager                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                 Service Layer (services/)                   │
│  - TaskManager: orchestrate all task operations             │
│  - Maintain task collection                                 │
│  - Assign unique IDs                                        │
│  - Enforce business rules                                   │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                  Model Layer (models/)                      │
│  - Task: data structure with id, description, status        │
│  - No behavior, pure data representation                    │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow

```text
User Input → menu.py → handlers.py → TaskManager → Task objects → Output
     │                                    │
     └── validation ──────────────────────┘
              (format errors return early)
```

## Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Storage structure | `dict[int, Task]` | O(1) lookup by ID; simple ID management |
| ID generation | Sequential counter | Predictable, never reused within session |
| Status representation | String enum ("pending", "completed") | Human-readable, simple equality check |
| Menu style | Numbered options | Intuitive for beginners, minimal typing |
| Input validation | At CLI layer | Fail fast, keep service layer clean |

## Requirement Traceability

| Requirement | Implementation Component |
|-------------|--------------------------|
| FR-001 (Add task) | `handlers.add_task()` → `TaskManager.add()` |
| FR-002 (Unique ID) | `TaskManager._next_id` counter |
| FR-003 (View tasks) | `handlers.view_tasks()` → `TaskManager.get_all()` |
| FR-004 (Mark complete) | `handlers.complete_task()` → `TaskManager.complete()` |
| FR-005 (Update task) | `handlers.update_task()` → `TaskManager.update()` |
| FR-006 (Delete task) | `handlers.delete_task()` → `TaskManager.delete()` |
| FR-007 (Validation) | `handlers.*` input validation |
| FR-008 (Menu) | `menu.display_menu()` |
| FR-009 (Confirmation) | `handlers.*` success messages |
| FR-010 (Exit) | `menu.run()` loop termination |
| FR-011 (In-memory) | `TaskManager._tasks: dict` |
| FR-012 (Interactive) | `menu.run()` main loop |
