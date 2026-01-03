"""CLI menu - main menu display and application loop."""

from src.services.task_manager import TaskManager
from src.cli.handlers import (
    add_task,
    view_tasks,
    complete_task,
    update_task,
    delete_task,
)
from src.cli.colors import bold, info


def display_menu() -> None:
    """Print the numbered menu options."""
    print()
    print("=" * 30)
    print(bold("       TODO APPLICATION"))
    print("=" * 30)
    print()
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Mark task complete")
    print("4. Update a task")
    print("5. Delete a task")
    print("6. Exit")
    print()


def run() -> None:
    """Main application loop.

    1. Display menu
    2. Get user choice
    3. Route to handler or exit
    4. Repeat until exit
    """
    manager = TaskManager()

    while True:
        display_menu()
        choice = input("Choose an option (1-6): ").strip()

        match choice:
            case "1":
                add_task(manager)
            case "2":
                view_tasks(manager)
            case "3":
                complete_task(manager)
            case "4":
                update_task(manager)
            case "5":
                delete_task(manager)
            case "6":
                print()
                if manager.count() > 0:
                    print(info("Note: All tasks will be lost since data is in-memory only."))
                print(info("Goodbye!"))
                break
            case _:
                print()
                print("Invalid option. Please choose 1-6.")
