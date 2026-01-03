# Implementation Plan: Phase I — Colored Terminal Output

**Branch**: `002-colored-terminal-output` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-colored-terminal-output/spec.md`

## Summary

Add color-coded terminal output to the existing console todo application to improve readability. Colors are applied only at the CLI layer using ANSI escape codes, keeping the core business logic unchanged. The feature includes color-coded task status (yellow for pending, green for completed), message types (green for success, red for errors, cyan for info), and visual emphasis for menu headers.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only - uses ANSI escape sequences)
**Storage**: N/A (enhancement to existing in-memory app)
**Testing**: Manual testing only (Phase I constraint)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (enhancement to existing)
**Performance Goals**: No performance impact (instant color rendering)
**Constraints**: CLI layer only, no external dependencies, graceful fallback for non-color terminals
**Scale/Scope**: Enhancement to single-user console application

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

The constitution template is unpopulated. For Phase I, baseline principles apply:

| Principle | Status | Notes |
|-----------|--------|-------|
| Separation of Concerns | PASS | Colors applied only in CLI layer |
| Single Responsibility | PASS | New colors module has one purpose |
| Simplicity (YAGNI) | PASS | Minimal color utility, no themes |
| No External Dependencies | PASS | Standard library only (ANSI codes) |
| Non-Breaking Change | PASS | All existing functionality preserved |

**Gate Status**: PASS - Proceed to implementation

## Project Structure

### Documentation (this feature)

```text
specs/002-colored-terminal-output/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── colors.md        # Color utility contract
├── checklists/          # Quality validation
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker (existing)
├── main.py              # Application entry point (existing)
├── models/
│   ├── __init__.py      # (existing)
│   └── task.py          # Task entity (unchanged)
├── services/
│   ├── __init__.py      # (existing)
│   └── task_manager.py  # Business logic (unchanged)
└── cli/
    ├── __init__.py      # (existing, update exports)
    ├── colors.py        # NEW: Color utility module
    ├── menu.py          # Update: Apply colors to menu
    └── handlers.py      # Update: Apply colors to messages
```

**Structure Decision**: Single project structure maintained. Only adding one new module (`colors.py`) and updating two existing CLI files (`menu.py`, `handlers.py`). No changes to models or services layers.

## Complexity Tracking

No violations. The design follows minimal complexity:
- Single new module (`colors.py`)
- Simple function-based color helpers
- No classes or inheritance needed
- No configuration system

## Architecture Overview

### Color Application Layer

```text
┌─────────────────────────────────────────────────────────────┐
│                  CLI Layer (cli/)                           │
│                                                             │
│  colors.py ──────────────────────────────────────────────┐  │
│  │ success(msg)   → green text                          │  │
│  │ error(msg)     → red text                            │  │
│  │ info(msg)      → cyan text                           │  │
│  │ warning(msg)   → yellow text                         │  │
│  │ bold(msg)      → bold text                           │  │
│  │ pending(msg)   → yellow text (task status)           │  │
│  │ completed(msg) → green text (task status)            │  │
│  └──────────────────────────────────────────────────────┘  │
│                         │                                   │
│                         ▼                                   │
│  handlers.py ←──── uses colors for messages                 │
│  menu.py     ←──── uses colors for display                  │
└─────────────────────────────────────────────────────────────┘
                          │
                          │ (no changes below this line)
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              Service Layer (services/)                      │
│              TaskManager - UNCHANGED                        │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                Model Layer (models/)                        │
│                Task - UNCHANGED                             │
└─────────────────────────────────────────────────────────────┘
```

### Color Scheme

| Element | ANSI Code | Example |
|---------|-----------|---------|
| Success messages | Green (32) | "Task added successfully!" |
| Error messages | Red (31) | "Error: Task not found" |
| Info messages | Cyan (36) | "No tasks yet" |
| Pending tasks | Yellow (33) | Status: pending |
| Completed tasks | Green (32) | Status: completed |
| Menu header | Bold (1) | "TODO APPLICATION" |

## Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Color implementation | ANSI escape codes | Standard, no dependencies |
| Color module location | `src/cli/colors.py` | Colors are presentation concern |
| Function style | Simple wrapper functions | Easy to use, no OOP overhead |
| Fallback behavior | Silent degradation | No crash on non-color terminals |
| Color reset | After each colored string | Prevent color bleeding |

## Requirement Traceability

| Requirement | Implementation Component |
|-------------|--------------------------|
| FR-001 (Pending yellow) | `colors.pending()` in `handlers.view_tasks()` |
| FR-002 (Completed green) | `colors.completed()` in `handlers.view_tasks()` |
| FR-003 (Success green) | `colors.success()` in all handlers |
| FR-004 (Error red) | `colors.error()` in all handlers |
| FR-005 (Info cyan) | `colors.info()` in `handlers.view_tasks()` |
| FR-006 (Menu bold) | `colors.bold()` in `menu.display_menu()` |
| FR-007 (CLI only) | All changes in `src/cli/` directory |
| FR-008 (Unchanged logic) | No changes to models/services |
| FR-009 (Graceful fallback) | Try/except in color functions |

## Files Changed

| File | Change Type | Description |
|------|-------------|-------------|
| `src/cli/colors.py` | NEW | Color utility functions |
| `src/cli/__init__.py` | MODIFY | Export color functions |
| `src/cli/handlers.py` | MODIFY | Apply colors to messages |
| `src/cli/menu.py` | MODIFY | Apply colors to menu display |
