"""TodoService for business logic and coordination."""
from typing import List
from src.models.task import Task
from src.repository.todo_repository import TodoRepository


class TodoService:
    """Coordinates operations between CLI and repository with business rule enforcement.

    Responsibilities:
    - Input validation
    - Business rules enforcement
    - Error handling
    - Coordination of multi-step operations
    """

    def __init__(self, repository: TodoRepository):
        """Initialize service with repository dependency.

        Args:
            repository: TodoRepository instance for data storage
        """
        self.repository = repository

    def create_task(self, title: str) -> Task:
        """Validate title, generate ID, create task.

        Args:
            title: Title for the new task

        Returns:
            Created Task object

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        # Validate title
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        # Generate ID and create task
        task_id = self.repository.get_next_id()
        task = Task(id=task_id, title=title.strip())

        # Add to repository
        self.repository.add(task)

        return task

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks
        """
        return self.repository.get_all()

    def update_task(self, task_id: int, new_title: str) -> None:
        """Validate and update task title.

        Args:
            task_id: ID of the task to update
            new_title: New title for the task

        Raises:
            ValueError: If title is empty or task ID not found
        """
        # Validate title
        if not new_title or not new_title.strip():
            raise ValueError("Task title cannot be empty")

        # Update in repository
        if not self.repository.update(task_id, new_title.strip()):
            raise ValueError(f"Task with ID {task_id} not found")

    def delete_task(self, task_id: int) -> None:
        """Remove task by ID.

        Args:
            task_id: ID of the task to delete

        Raises:
            ValueError: If task ID not found
        """
        if not self.repository.delete(task_id):
            raise ValueError(f"Task with ID {task_id} not found")

    def complete_task(self, task_id: int) -> bool:
        """Mark task as completed.

        Args:
            task_id: ID of the task to mark complete

        Returns:
            True if task was newly completed, False if already completed

        Raises:
            ValueError: If task ID not found
        """
        task = self.repository.get_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")

        # Check if already completed (idempotent)
        if task.completed:
            return False

        # Mark complete
        self.repository.mark_complete(task_id)
        return True
