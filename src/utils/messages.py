"""User feedback message formatting utilities."""


def success(message: str) -> str:
    """Format success message.

    Args:
        message: Success message text

    Returns:
        Formatted success message with indicator
    """
    try:
        return f"✓ {message}"
    except UnicodeEncodeError:
        return f"[OK] {message}"


def error(message: str) -> str:
    """Format error message.

    Args:
        message: Error message text

    Returns:
        Formatted error message with indicator
    """
    try:
        return f"✗ Error: {message}"
    except UnicodeEncodeError:
        return f"[ERROR] {message}"


def info(message: str) -> str:
    """Format info message.

    Args:
        message: Info message text

    Returns:
        Formatted info message with indicator
    """
    try:
        return f"ℹ {message}"
    except UnicodeEncodeError:
        return f"[INFO] {message}"
