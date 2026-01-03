"""Task entity - represents a single todo item."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo item in the application.

    Attributes:
        id: Unique identifier assigned on creation (>= 1)
        description: User-provided task description (1-500 characters)
        status: Current completion state ("pending" or "completed")
    """

    id: int
    description: str
    status: str = "pending"
