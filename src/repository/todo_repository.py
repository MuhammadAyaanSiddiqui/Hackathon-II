"""TodoRepository for managing in-memory task storage."""
from typing import List, Optional
from src.models.task import Task


class TodoRepository:
    """Manages in-memory storage and retrieval of Task objects.

    Storage mechanism: Python list containing Task objects.
    """

    def __init__(self):
        """Initialize empty task storage."""
        self._tasks: List[Task] = []

    def get_next_id(self) -> int:
        """Return next available ID (current count + 1).

        Returns:
            Next sequential ID starting from 1
        """
        return len(self._tasks) + 1

    def add(self, task: Task) -> None:
        """Append task to storage.

        Args:
            task: Task object to add
        """
        self._tasks.append(task)

    def get_all(self) -> List[Task]:
        """Return all tasks (empty list if none).

        Returns:
            List of all tasks in creation order
        """
        return self._tasks.copy()

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Find task by ID, return None if not found.

        Args:
            task_id: ID of the task to find

        Returns:
            Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update(self, task_id: int, title: str) -> bool:
        """Update task title, return True if found, False otherwise.

        Args:
            task_id: ID of the task to update
            title: New title for the task

        Returns:
            True if task was found and updated, False otherwise
        """
        task = self.get_by_id(task_id)
        if task:
            task.title = title
            return True
        return False

    def delete(self, task_id: int) -> bool:
        """Remove task, return True if found, False otherwise.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was found and deleted, False otherwise
        """
        task = self.get_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """Set completed=True, return True if found, False otherwise.

        Args:
            task_id: ID of the task to mark complete

        Returns:
            True if task was found and marked complete, False otherwise
        """
        task = self.get_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False
