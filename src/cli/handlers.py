"""CLI handlers - command handlers for all task operations."""

from src.services.task_manager import TaskManager
from src.cli.colors import success, error, info, pending, completed


def validate_description(description: str) -> tuple[bool, str, str]:
    """Validate task description input.

    Args:
        description: Raw user input

    Returns:
        Tuple of (is_valid, validated_description, error_message)
    """
    stripped = description.strip()
    if not stripped:
        return (False, "", error("Error: Task description cannot be empty."))
    if len(stripped) > 500:
        truncated = stripped[:500]
        return (True, truncated, "Warning: Description truncated to 500 characters.")
    return (True, stripped, "")


def validate_task_id(id_input: str, manager: TaskManager) -> tuple[bool, int, str]:
    """Validate task ID input.

    Args:
        id_input: Raw user input for task ID
        manager: TaskManager instance to check existence

    Returns:
        Tuple of (is_valid, task_id, error_message)
    """
    stripped = id_input.strip()
    if not stripped.isdigit():
        return (False, 0, error("Error: Please enter a valid task ID (number)."))
    task_id = int(stripped)
    if manager.get(task_id) is None:
        return (False, 0, error(f"Error: Task with ID {task_id} not found."))
    return (True, task_id, "")


def add_task(manager: TaskManager) -> None:
    """Prompt for description, validate, add task, display confirmation."""
    print()
    description = input("Enter task description: ")
    is_valid, validated_desc, message = validate_description(description)

    if message:
        print(message)

    if not is_valid:
        return

    task = manager.add(validated_desc)
    print(success(f"Task added successfully! (ID: {task.id})"))


def view_tasks(manager: TaskManager) -> None:
    """Get all tasks, format and display, or show empty message."""
    tasks = manager.get_all()
    print()

    if not tasks:
        print(info("No tasks yet. Add your first task!"))
        return

    print("Your Tasks:")
    print("-----------")
    for task in tasks:
        print(f"[{task.id}] {task.description}")
        status_color = pending if task.status == "pending" else completed
        print(f"    Status: {status_color(task.status)}")
        print()
    print("-----------")
    print(f"Total: {len(tasks)} task{'s' if len(tasks) != 1 else ''}")


def complete_task(manager: TaskManager) -> None:
    """Prompt for ID, validate, mark complete, display result."""
    print()
    id_input = input("Enter task ID to mark complete: ")
    is_valid, task_id, err_msg = validate_task_id(id_input, manager)

    if not is_valid:
        print(err_msg)
        return

    result, status = manager.complete(task_id)
    if status == "completed":
        print(success(f"Task {task_id} marked as complete."))
    elif status == "already_complete":
        print(info(f"Task {task_id} is already complete."))


def update_task(manager: TaskManager) -> None:
    """Prompt for ID, validate, prompt for description, update, display result."""
    print()
    id_input = input("Enter task ID to update: ")
    is_valid, task_id, err_msg = validate_task_id(id_input, manager)

    if not is_valid:
        print(err_msg)
        return

    new_description = input("Enter new description: ")
    desc_valid, validated_desc, message = validate_description(new_description)

    if message:
        print(message)

    if not desc_valid:
        return

    manager.update(task_id, validated_desc)
    print(success(f"Task {task_id} updated successfully."))


def delete_task(manager: TaskManager) -> None:
    """Prompt for ID, validate, delete, display result."""
    print()
    id_input = input("Enter task ID to delete: ")
    is_valid, task_id, err_msg = validate_task_id(id_input, manager)

    if not is_valid:
        print(err_msg)
        return

    manager.delete(task_id)
    print(success(f"Task {task_id} deleted."))
