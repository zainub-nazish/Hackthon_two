# Contract: Colors Utility Module

**Feature**: 002-colored-terminal-output
**Date**: 2026-01-02
**Layer**: CLI (src/cli/colors.py)

## Overview

The colors module provides simple functions to apply ANSI color codes to terminal output. Each function takes a string message and returns the same message wrapped with appropriate ANSI escape sequences.

## Module Interface

```python
"""CLI colors utility - ANSI escape code helpers for colored terminal output."""


def success(msg: str) -> str:
    """Apply green color to indicate success.

    Args:
        msg: Message to colorize

    Returns:
        Message wrapped with green ANSI codes

    Usage:
        print(success("Task added successfully!"))
    """


def error(msg: str) -> str:
    """Apply red color to indicate error.

    Args:
        msg: Message to colorize

    Returns:
        Message wrapped with red ANSI codes

    Usage:
        print(error("Error: Task not found"))
    """


def info(msg: str) -> str:
    """Apply cyan color for informational messages.

    Args:
        msg: Message to colorize

    Returns:
        Message wrapped with cyan ANSI codes

    Usage:
        print(info("No tasks yet. Add your first task!"))
    """


def warning(msg: str) -> str:
    """Apply yellow color for warnings.

    Args:
        msg: Message to colorize

    Returns:
        Message wrapped with yellow ANSI codes

    Usage:
        print(warning("Description truncated to 500 characters"))
    """


def bold(msg: str) -> str:
    """Apply bold formatting for emphasis.

    Args:
        msg: Message to format

    Returns:
        Message wrapped with bold ANSI codes

    Usage:
        print(bold("TODO APPLICATION"))
    """


def pending(msg: str) -> str:
    """Apply yellow color for pending task status.

    Args:
        msg: Message to colorize (typically "pending")

    Returns:
        Message wrapped with yellow ANSI codes

    Usage:
        print(f"Status: {pending('pending')}")
    """


def completed(msg: str) -> str:
    """Apply green color for completed task status.

    Args:
        msg: Message to colorize (typically "completed")

    Returns:
        Message wrapped with green ANSI codes

    Usage:
        print(f"Status: {completed('completed')}")
    """
```

## ANSI Code Constants

```python
# ANSI escape code constants
RESET = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
BOLD = "\033[1m"
```

## Implementation Pattern

Each color function follows the same pattern:

```python
def color_name(msg: str) -> str:
    return f"{COLOR_CODE}{msg}{RESET}"
```

## Usage in Handlers

### handlers.py Changes

```python
from src.cli.colors import success, error, info, warning, pending, completed

# In add_task():
print(success(f"Task added successfully! (ID: {task.id})"))

# In view_tasks():
if not tasks:
    print(info("No tasks yet. Add your first task!"))
    return

for task in tasks:
    status_color = pending if task.status == "pending" else completed
    print(f"[{task.id}] {task.description}")
    print(f"    Status: {status_color(task.status)}")

# In validation errors:
print(error("Error: Task description cannot be empty."))
print(error(f"Error: Task with ID {task_id} not found."))
```

### menu.py Changes

```python
from src.cli.colors import bold, info

# In display_menu():
print()
print("=" * 30)
print(bold("       TODO APPLICATION"))
print("=" * 30)

# In exit handling:
if manager.count() > 0:
    print(info("Note: All tasks will be lost since data is in-memory only."))
print(info("Goodbye!"))
```

## Error Handling

The color functions do not raise exceptions. If ANSI codes are not supported by the terminal:
- Colors simply don't render
- Text is displayed without formatting
- Application continues to function normally

## Testing Checklist

- [ ] success() produces green text
- [ ] error() produces red text
- [ ] info() produces cyan text
- [ ] warning() produces yellow text
- [ ] bold() produces bold text
- [ ] pending() produces yellow text
- [ ] completed() produces green text
- [ ] All functions include reset code to prevent color bleeding
- [ ] Application works on terminals without color support
