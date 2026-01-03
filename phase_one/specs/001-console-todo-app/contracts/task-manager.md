# Contract: TaskManager Service

**Feature**: 001-console-todo-app
**Date**: 2026-01-01
**Layer**: Service (src/services/task_manager.py)

## Overview

TaskManager is the central service responsible for all task operations. It encapsulates the in-memory storage and enforces business rules. The CLI layer interacts exclusively with TaskManager—never directly with Task entities or the storage dict.

## Class Interface

```python
class TaskManager:
    """Manages the in-memory collection of tasks."""

    def __init__(self) -> None:
        """Initialize empty task collection and ID counter."""

    def add(self, description: str) -> Task:
        """
        Create a new task with the given description.

        Args:
            description: Task description (1-500 characters, pre-validated)

        Returns:
            The newly created Task with assigned ID

        Side Effects:
            - Increments internal ID counter
            - Stores task in collection
        """

    def get_all(self) -> list[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all tasks (may be empty)
            Tasks are returned in insertion order
        """

    def get(self, task_id: int) -> Task | None:
        """
        Retrieve a specific task by ID.

        Args:
            task_id: The unique task identifier

        Returns:
            Task if found, None otherwise
        """

    def update(self, task_id: int, description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id: The unique task identifier
            description: New description (1-500 characters, pre-validated)

        Returns:
            True if task was found and updated, False if not found
        """

    def delete(self, task_id: int) -> bool:
        """
        Remove a task from the collection.

        Args:
            task_id: The unique task identifier

        Returns:
            True if task was found and deleted, False if not found
        """

    def complete(self, task_id: int) -> tuple[bool, str]:
        """
        Mark a task as completed.

        Args:
            task_id: The unique task identifier

        Returns:
            Tuple of (success: bool, message: str)
            - (True, "completed") if task was pending and is now complete
            - (True, "already_complete") if task was already completed
            - (False, "not_found") if task ID does not exist
        """

    def count(self) -> int:
        """
        Get the total number of tasks.

        Returns:
            Number of tasks in collection
        """
```

## Method Contracts

### add(description)

**Preconditions**:
- `description` is a non-empty string
- `description` length <= 500 characters

**Postconditions**:
- New Task created with next sequential ID
- Task status is "pending"
- Task stored in collection
- ID counter incremented
- Returns the new Task

**Error Handling**:
- Assumes input is pre-validated by CLI layer
- No exceptions thrown

### get_all()

**Preconditions**: None

**Postconditions**:
- Returns list of all Task objects
- Original collection unchanged
- List is in insertion order

**Error Handling**:
- Returns empty list if no tasks exist

### get(task_id)

**Preconditions**:
- `task_id` is an integer

**Postconditions**:
- Returns Task if ID exists
- Returns None if ID not found
- Collection unchanged

**Error Handling**:
- No exceptions thrown

### update(task_id, description)

**Preconditions**:
- `task_id` is an integer
- `description` is a non-empty string <= 500 characters

**Postconditions**:
- If task found: description updated, returns True
- If task not found: collection unchanged, returns False

**Error Handling**:
- No exceptions thrown

### delete(task_id)

**Preconditions**:
- `task_id` is an integer

**Postconditions**:
- If task found: task removed from collection, returns True
- If task not found: collection unchanged, returns False
- ID is not reused

**Error Handling**:
- No exceptions thrown

### complete(task_id)

**Preconditions**:
- `task_id` is an integer

**Postconditions**:
- If task found and pending: status changes to "completed", returns (True, "completed")
- If task found and already completed: unchanged, returns (True, "already_complete")
- If task not found: returns (False, "not_found")

**Error Handling**:
- No exceptions thrown

## CLI Layer Contract

The CLI layer (handlers.py) is responsible for:

1. **Input Capture**: Using `input()` to get user strings
2. **Input Validation**:
   - Check for empty strings
   - Parse and validate numeric IDs
   - Enforce length limits
3. **TaskManager Calls**: Invoke appropriate method
4. **Output Formatting**: Convert results to user-friendly messages
5. **Error Display**: Show validation errors without crashing

### Handler Function Signatures

```python
def add_task(manager: TaskManager) -> None:
    """Prompt for description, validate, add task, display confirmation."""

def view_tasks(manager: TaskManager) -> None:
    """Get all tasks, format and display, or show empty message."""

def update_task(manager: TaskManager) -> None:
    """Prompt for ID, validate, prompt for description, update, display result."""

def delete_task(manager: TaskManager) -> None:
    """Prompt for ID, validate, delete, display result."""

def complete_task(manager: TaskManager) -> None:
    """Prompt for ID, validate, mark complete, display result."""
```

## Menu Contract

```python
def display_menu() -> None:
    """Print the numbered menu options."""

def run() -> None:
    """
    Main application loop.

    1. Display menu
    2. Get user choice
    3. Route to handler or exit
    4. Repeat until exit
    """
```

### Menu Options

| Option | Label | Handler |
|--------|-------|---------|
| 1 | Add a task | `add_task()` |
| 2 | View all tasks | `view_tasks()` |
| 3 | Mark task complete | `complete_task()` |
| 4 | Update a task | `update_task()` |
| 5 | Delete a task | `delete_task()` |
| 6 | Exit | `exit()` |

## Message Templates

### Success Messages

```text
Add:      "Task added successfully! (ID: {id})"
Update:   "Task {id} updated successfully."
Delete:   "Task {id} deleted."
Complete: "Task {id} marked as complete."
          "Task {id} is already complete."
Exit:     "Goodbye! (Note: All tasks have been cleared from memory)"
```

### Error Messages

```text
Empty description: "Error: Task description cannot be empty."
Long description:  "Warning: Description truncated to 500 characters."
Invalid ID:        "Error: Please enter a valid task ID (number)."
Not found:         "Error: Task with ID {id} not found."
Invalid option:    "Invalid option. Please choose 1-6."
```

### View Format

```text
Empty:
"No tasks yet. Add your first task!"

With tasks:
"
Your Tasks:
-----------
[1] Buy groceries
    Status: pending

[2] Call mom
    Status: completed

[3] Finish report
    Status: pending
-----------
Total: 3 tasks
"
```
