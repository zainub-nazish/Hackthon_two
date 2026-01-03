"""TaskManager service - manages the in-memory collection of tasks."""

from src.models.task import Task


class TaskManager:
    """Manages the in-memory collection of tasks.

    Encapsulates storage and enforces business rules. The CLI layer
    interacts exclusively with TaskManager.
    """

    def __init__(self) -> None:
        """Initialize empty task collection and ID counter."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Task:
        """Create a new task with the given description.

        Args:
            description: Task description (1-500 characters, pre-validated)

        Returns:
            The newly created Task with assigned ID
        """
        task = Task(id=self._next_id, description=description, status="pending")
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_all(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks in insertion order (may be empty)
        """
        return list(self._tasks.values())

    def get(self, task_id: int) -> Task | None:
        """Retrieve a specific task by ID.

        Args:
            task_id: The unique task identifier

        Returns:
            Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update(self, task_id: int, description: str) -> bool:
        """Update the description of an existing task.

        Args:
            task_id: The unique task identifier
            description: New description (1-500 characters, pre-validated)

        Returns:
            True if task was found and updated, False if not found
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False
        task.description = description
        return True

    def delete(self, task_id: int) -> bool:
        """Remove a task from the collection.

        Args:
            task_id: The unique task identifier

        Returns:
            True if task was found and deleted, False if not found
        """
        if task_id not in self._tasks:
            return False
        del self._tasks[task_id]
        return True

    def complete(self, task_id: int) -> tuple[bool, str]:
        """Mark a task as completed.

        Args:
            task_id: The unique task identifier

        Returns:
            Tuple of (success: bool, message: str)
            - (True, "completed") if task was pending and is now complete
            - (True, "already_complete") if task was already completed
            - (False, "not_found") if task ID does not exist
        """
        task = self._tasks.get(task_id)
        if task is None:
            return (False, "not_found")
        if task.status == "completed":
            return (True, "already_complete")
        task.status = "completed"
        return (True, "completed")

    def count(self) -> int:
        """Get the total number of tasks.

        Returns:
            Number of tasks in collection
        """
        return len(self._tasks)
