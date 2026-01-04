"""Input validation utilities for CLI."""


def validate_title(title: str) -> bool:
    """Validate task title is non-empty and non-whitespace.

    Args:
        title: Title to validate

    Returns:
        True if valid, False otherwise
    """
    return bool(title and title.strip())


def validate_id(id_str: str) -> tuple[bool, int]:
    """Validate task ID is a positive integer.

    Args:
        id_str: String representation of ID

    Returns:
        Tuple of (is_valid, parsed_id)
        If invalid, parsed_id will be -1
    """
    try:
        task_id = int(id_str)
        if task_id > 0:
            return True, task_id
        return False, -1
    except ValueError:
        return False, -1
