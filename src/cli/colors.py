"""CLI colors utility - ANSI escape code helpers for colored terminal output."""

# ANSI escape code constants
RESET = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
BOLD = "\033[1m"


def success(msg: str) -> str:
    """Apply green color to indicate success.

    Args:
        msg: Message to colorize

    Returns:
        Message wrapped with green ANSI codes
    """
    return f"{GREEN}{msg}{RESET}"


def error(msg: str) -> str:
    """Apply red color to indicate error.

    Args:
        msg: Message to colorize

    Returns:
        Message wrapped with red ANSI codes
    """
    return f"{RED}{msg}{RESET}"


def info(msg: str) -> str:
    """Apply cyan color for informational messages.

    Args:
        msg: Message to colorize

    Returns:
        Message wrapped with cyan ANSI codes
    """
    return f"{CYAN}{msg}{RESET}"


def warning(msg: str) -> str:
    """Apply yellow color for warnings.

    Args:
        msg: Message to colorize

    Returns:
        Message wrapped with yellow ANSI codes
    """
    return f"{YELLOW}{msg}{RESET}"


def bold(msg: str) -> str:
    """Apply bold formatting for emphasis.

    Args:
        msg: Message to format

    Returns:
        Message wrapped with bold ANSI codes
    """
    return f"{BOLD}{msg}{RESET}"


def pending(msg: str) -> str:
    """Apply yellow color for pending task status.

    Args:
        msg: Message to colorize (typically "pending")

    Returns:
        Message wrapped with yellow ANSI codes
    """
    return f"{YELLOW}{msg}{RESET}"


def completed(msg: str) -> str:
    """Apply green color for completed task status.

    Args:
        msg: Message to colorize (typically "completed")

    Returns:
        Message wrapped with green ANSI codes
    """
    return f"{GREEN}{msg}{RESET}"
