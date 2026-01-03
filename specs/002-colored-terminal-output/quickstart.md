# Quickstart: Phase I — Colored Terminal Output

**Feature**: 002-colored-terminal-output
**Date**: 2026-01-02

## Prerequisites

- Python 3.13 or higher
- Existing todo application from feature 001-console-todo-app
- Terminal that supports ANSI colors (Windows 10+, macOS, Linux)

## Running the Application

```bash
# From repository root
uv run python -m src.main
```

## Expected Behavior

### Main Menu (with colors)

```text
==============================
       TODO APPLICATION        <- Bold/emphasized
==============================

1. Add a task
2. View all tasks
3. Mark task complete
4. Update a task
5. Delete a task
6. Exit

Choose an option (1-6):
```

### Task List Display

```text
Your Tasks:
-----------
[1] Buy groceries
    Status: pending          <- Yellow

[2] Call mom
    Status: completed        <- Green

[3] Finish report
    Status: pending          <- Yellow
-----------
Total: 3 tasks
```

### Success Messages (Green)

```text
Task added successfully! (ID: 1)    <- Green
Task 2 updated successfully.        <- Green
Task 3 marked as complete.          <- Green
Task 1 deleted.                     <- Green
```

### Error Messages (Red)

```text
Error: Task description cannot be empty.    <- Red
Error: Please enter a valid task ID.        <- Red
Error: Task with ID 99 not found.           <- Red
```

### Info Messages (Cyan)

```text
No tasks yet. Add your first task!                           <- Cyan
Note: All tasks will be lost since data is in-memory only.   <- Cyan
Goodbye!                                                      <- Cyan
```

## Manual Testing Checklist

After implementation, verify color output:

### P1: Task Status Colors
- [ ] Pending tasks display status in yellow
- [ ] Completed tasks display status in green
- [ ] Both colors visible when viewing mixed list

### P1: Success Messages
- [ ] "Task added successfully" appears in green
- [ ] "Task updated successfully" appears in green
- [ ] "Task marked as complete" appears in green
- [ ] "Task deleted" appears in green

### P1: Error Messages
- [ ] Empty description error appears in red
- [ ] Invalid task ID error appears in red
- [ ] Task not found error appears in red

### P2: Info Messages
- [ ] "No tasks yet" appears in cyan
- [ ] Exit messages appear in cyan

### P2: Menu Styling
- [ ] Application title is bold or emphasized
- [ ] Menu remains readable

### Edge Cases
- [ ] Application works on terminal without color support (plain text)
- [ ] Colors don't "bleed" to subsequent output
- [ ] All existing functionality still works

## Color Reference

| Message Type | Color | ANSI Code |
|--------------|-------|-----------|
| Success | Green | 32 |
| Error | Red | 31 |
| Info | Cyan | 36 |
| Warning/Pending | Yellow | 33 |
| Bold | Bold | 1 |
| Completed | Green | 32 |

## Troubleshooting

### Colors Not Showing

1. **Windows**: Ensure Windows 10 build 1511+ or use Windows Terminal
2. **IDE Console**: Some IDE consoles don't support ANSI; use external terminal
3. **SSH**: Ensure terminal type is set correctly (xterm-256color)

### Colors "Bleeding"

If colors appear on subsequent lines, ensure each colored string ends with reset code (`\033[0m`).

## Development Notes

### Files Changed

| File | Change |
|------|--------|
| `src/cli/colors.py` | NEW - color utility functions |
| `src/cli/__init__.py` | MODIFY - export color functions |
| `src/cli/handlers.py` | MODIFY - apply colors to messages |
| `src/cli/menu.py` | MODIFY - apply colors to display |

### Files Unchanged

- `src/models/task.py` - no changes
- `src/services/task_manager.py` - no changes
- `src/main.py` - no changes

### Code Generation

All code changes will be generated via Claude Code following the `/sp.tasks` → `/sp.implement` workflow.
