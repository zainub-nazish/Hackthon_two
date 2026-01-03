# Data Model: Phase I — Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-01
**Source**: [spec.md](./spec.md) Key Entities section

## Entities

### Task

Represents a single todo item in the application.

**Fields**:

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | `int` | Required, unique, immutable, >= 1 | Unique identifier assigned on creation |
| `description` | `str` | Required, 1-500 characters | User-provided task description |
| `status` | `str` | Required, one of: "pending", "completed" | Current completion state |

**Business Rules**:
- ID is assigned sequentially starting from 1
- ID is never reused within a session
- Description must not be empty or whitespace-only
- Status defaults to "pending" on creation
- Only pending tasks can be marked complete

**State Transitions**:

```text
┌─────────────┐     complete()     ┌─────────────┐
│   pending   │ ─────────────────► │  completed  │
└─────────────┘                    └─────────────┘
     │                                    │
     │ (no reverse transition)            │
     └────────────────────────────────────┘
```

**Example**:

```python
Task(id=1, description="Buy groceries", status="pending")
Task(id=2, description="Call mom", status="completed")
```

### TaskCollection

In-memory storage for all Task instances. Implemented as `dict[int, Task]`.

**Characteristics**:
- Key: Task ID (int)
- Value: Task instance
- Maintains insertion order (Python 3.7+ dict behavior)
- Supports O(1) operations for add, get, update, delete

**Operations**:

| Operation | Method | Input | Output |
|-----------|--------|-------|--------|
| Add | `add(description)` | description: str | Task (newly created) |
| Get All | `get_all()` | — | list[Task] |
| Get One | `get(id)` | id: int | Task or None |
| Update | `update(id, description)` | id: int, description: str | bool (success) |
| Delete | `delete(id)` | id: int | bool (success) |
| Complete | `complete(id)` | id: int | bool (success) |

## Validation Rules

### Description Validation

```text
Input: raw user string
├── Strip leading/trailing whitespace
├── Check length > 0 → if empty, reject with "Description cannot be empty"
├── Check length <= 500 → if exceeded, truncate with warning
└── Accept all printable characters
Output: validated description string
```

### ID Validation

```text
Input: raw user string
├── Check is numeric → if not, reject with "Please enter a valid task ID"
├── Convert to int
├── Check exists in collection → if not, reject with "Task not found"
└── Return task reference
Output: Task instance or error message
```

## Data Flow Diagrams

### Add Task Flow

```text
User enters description
        │
        ▼
┌───────────────────┐
│ Validate input    │
│ (not empty,       │
│  max 500 chars)   │
└───────────────────┘
        │
        ▼
┌───────────────────┐
│ TaskManager.add() │
│ - Generate ID     │
│ - Create Task     │
│ - Store in dict   │
└───────────────────┘
        │
        ▼
Display confirmation with ID
```

### View Tasks Flow

```text
User selects "View all tasks"
        │
        ▼
┌───────────────────┐
│ TaskManager       │
│ .get_all()        │
└───────────────────┘
        │
        ▼
┌───────────────────┐
│ Format each task: │
│ [ID] Description  │
│      [Status]     │
└───────────────────┘
        │
        ▼
Display formatted list
(or "No tasks" message)
```

### Update/Delete/Complete Flow

```text
User enters task ID
        │
        ▼
┌───────────────────┐
│ Validate ID       │
│ (numeric, exists) │
└───────────────────┘
        │
        ├── Invalid → Display error, return to menu
        │
        ▼ Valid
┌───────────────────┐
│ Perform operation │
│ on TaskManager    │
└───────────────────┘
        │
        ▼
Display confirmation
```

## Sample Data States

### Empty State

```python
tasks = {}  # No tasks
next_id = 1
```

### After Adding Tasks

```python
tasks = {
    1: Task(id=1, description="Buy groceries", status="pending"),
    2: Task(id=2, description="Call mom", status="pending"),
    3: Task(id=3, description="Finish report", status="pending")
}
next_id = 4
```

### After Completing Task 2

```python
tasks = {
    1: Task(id=1, description="Buy groceries", status="pending"),
    2: Task(id=2, description="Call mom", status="completed"),
    3: Task(id=3, description="Finish report", status="pending")
}
next_id = 4
```

### After Deleting Task 1

```python
tasks = {
    2: Task(id=2, description="Call mom", status="completed"),
    3: Task(id=3, description="Finish report", status="pending")
}
next_id = 4  # ID 1 is not reused
```
