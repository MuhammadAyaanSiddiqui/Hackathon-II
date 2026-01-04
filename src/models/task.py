"""Task model representing a single todo item."""


class Task:
    """Represents a single todo item.

    Attributes:
        id (int): Unique identifier, sequential starting from 1
        title (str): Description of the task (non-empty string)
        completed (bool): Completion status (True = done, False = pending)
    """

    def __init__(self, id: int, title: str, completed: bool = False):
        """Initialize a new Task.

        Args:
            id: Unique identifier for the task
            title: Description of the task
            completed: Completion status (defaults to False)
        """
        self.id = id
        self.title = title
        self.completed = completed

    def __repr__(self):
        """Return string representation of Task."""
        status = "Completed" if self.completed else "Pending"
        return f"Task(id={self.id}, title='{self.title}', status={status})"
