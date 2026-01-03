"""CLI package - Command-line interface layer."""

from .handlers import add_task, view_tasks, complete_task, update_task, delete_task
from .menu import display_menu, run
from .colors import success, error, info, warning, bold, pending, completed

__all__ = [
    "add_task",
    "view_tasks",
    "complete_task",
    "update_task",
    "delete_task",
    "display_menu",
    "run",
    "success",
    "error",
    "info",
    "warning",
    "bold",
    "pending",
    "completed",
]
