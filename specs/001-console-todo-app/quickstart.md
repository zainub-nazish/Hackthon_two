# Quickstart: Phase I — Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-01

## Prerequisites

- Python 3.13 or higher
- UV package manager installed

## Project Setup

### 1. Initialize UV Project

```bash
# From repository root
uv init --python 3.13

# Verify Python version
uv run python --version
```

### 2. Project Structure

After implementation, the project will have this structure:

```text
phase_one/
├── pyproject.toml       # UV project configuration
├── src/
│   ├── __init__.py
│   ├── main.py          # Entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_manager.py
│   └── cli/
│       ├── __init__.py
│       ├── menu.py
│       └── handlers.py
└── specs/
    └── 001-console-todo-app/
        ├── spec.md
        ├── plan.md
        └── ...
```

## Running the Application

```bash
# From repository root
uv run python -m src.main
```

## Expected Behavior

### Main Menu

```text
==============================
       TODO APPLICATION
==============================

1. Add a task
2. View all tasks
3. Mark task complete
4. Update a task
5. Delete a task
6. Exit

Choose an option (1-6):
```

### Sample Session

```text
Choose an option (1-6): 1

Enter task description: Buy groceries
Task added successfully! (ID: 1)

Choose an option (1-6): 1

Enter task description: Call mom
Task added successfully! (ID: 2)

Choose an option (1-6): 2

Your Tasks:
-----------
[1] Buy groceries
    Status: pending

[2] Call mom
    Status: pending
-----------
Total: 2 tasks

Choose an option (1-6): 3

Enter task ID to mark complete: 1
Task 1 marked as complete.

Choose an option (1-6): 2

Your Tasks:
-----------
[1] Buy groceries
    Status: completed

[2] Call mom
    Status: pending
-----------
Total: 2 tasks

Choose an option (1-6): 6

Goodbye! (Note: All tasks have been cleared from memory)
```

## Manual Testing Checklist

After implementation, verify each user story:

### P1: Add Task
- [ ] Can add a task with description
- [ ] Task gets unique ID
- [ ] Empty description shows error

### P1: View Tasks
- [ ] Shows all tasks with ID and status
- [ ] Shows "no tasks" when empty
- [ ] Distinguishes pending/completed

### P2: Mark Complete
- [ ] Can mark pending task as complete
- [ ] Shows "already complete" for completed tasks
- [ ] Shows error for non-existent ID

### P3: Update Task
- [ ] Can change task description
- [ ] Shows error for non-existent ID
- [ ] Shows error for empty description

### P3: Delete Task
- [ ] Can remove task by ID
- [ ] Shows error for non-existent ID
- [ ] Deleted task no longer appears

### P1: Exit
- [ ] Clean exit with farewell message
- [ ] Warns about data loss

## Error Handling Verification

Test these error scenarios:

| Input | Expected Response |
|-------|-------------------|
| Empty description | "Error: Task description cannot be empty." |
| Non-numeric ID | "Error: Please enter a valid task ID (number)." |
| Non-existent ID | "Error: Task with ID {n} not found." |
| Invalid menu option | "Invalid option. Please choose 1-6." |
| Very long description | Warning + truncation to 500 chars |

## Development Notes

### No External Dependencies

This application uses only Python standard library:
- `dataclasses` for Task entity
- `input()` / `print()` for I/O
- Built-in `dict` for storage

### No Persistence

All data exists only in memory. Exiting the application clears all tasks. This is by design for Phase I.

### Code Generation

All code will be generated via Claude Code following the `/sp.tasks` → `/sp.implement` workflow. No manual coding required.
