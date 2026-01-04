"""CLI menu functions for user interaction."""
from typing import Optional
from src.services.todo_service import TodoService
from src.cli.validators import validate_id
from src.utils.messages import success, error, info


def display_menu() -> None:
    """Display the main menu with all available options."""
    print("\n=================================")
    print("    TODO APPLICATION MENU")
    print("=================================")
    print()
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Exit")
    print()


def get_menu_choice() -> Optional[int]:
    """Get and validate menu choice from user.

    Returns:
        Valid menu choice (1-6) or None if invalid
    """
    try:
        choice_str = input("Enter your choice (1-6): ").strip()
        choice = int(choice_str)
        if 1 <= choice <= 6:
            return choice
        else:
            print(error("Invalid choice. Please enter a number between 1 and 6."))
            return None
    except ValueError:
        print(error("Invalid choice. Please enter a number between 1 and 6."))
        return None


def handle_add_task(service: TodoService) -> None:
    """Handle adding a new task.

    Args:
        service: TodoService instance
    """
    title = input("Enter task title: ").strip()

    try:
        task = service.create_task(title)
        print(success(f"Task added successfully! (ID: {task.id})"))
        print(f'Task: "{task.title}"')
    except ValueError as e:
        print(error(str(e) + " Please try again."))


def format_task_list(tasks: list) -> str:
    """Format task list for display.

    Args:
        tasks: List of Task objects

    Returns:
        Formatted string representation of task list
    """
    if not tasks:
        return ""

    lines = []
    lines.append("\n=================================")
    lines.append("       YOUR TODO LIST")
    lines.append("=================================")
    lines.append("")
    lines.append("ID | Status    | Task")
    lines.append("---+-----------+---------------------------")

    for task in tasks:
        status = "Completed" if task.completed else "Pending"
        lines.append(f"{task.id:<2} | {status:<9} | {task.title}")

    # Count completed and pending
    completed_count = sum(1 for t in tasks if t.completed)
    pending_count = len(tasks) - completed_count

    lines.append("")
    lines.append(f"Total: {len(tasks)} tasks ({completed_count} completed, {pending_count} pending)")

    return "\n".join(lines)


def handle_view_tasks(service: TodoService) -> None:
    """Handle viewing all tasks.

    Args:
        service: TodoService instance
    """
    tasks = service.get_all_tasks()

    if not tasks:
        print("\nNo tasks found. Your todo list is empty.")
    else:
        print(format_task_list(tasks))


def handle_update_task(service: TodoService) -> None:
    """Handle updating a task title.

    Args:
        service: TodoService instance
    """
    id_str = input("Enter task ID to update: ").strip()
    is_valid, task_id = validate_id(id_str)

    if not is_valid:
        print(error("Task ID must be a number."))
        return

    new_title = input("Enter new task title: ").strip()

    try:
        service.update_task(task_id, new_title)
        print(success("Task updated successfully!"))
        print(f'Updated task: "{new_title}" (ID: {task_id})')
    except ValueError as e:
        print(error(str(e)))


def handle_delete_task(service: TodoService) -> None:
    """Handle deleting a task.

    Args:
        service: TodoService instance
    """
    id_str = input("Enter task ID to delete: ").strip()
    is_valid, task_id = validate_id(id_str)

    if not is_valid:
        print(error("Task ID must be a number."))
        return

    # Get task details before deleting for confirmation message
    task = service.repository.get_by_id(task_id)

    try:
        service.delete_task(task_id)
        print(success("Task deleted successfully!"))
        if task:
            print(f'Deleted task: "{task.title}" (ID: {task_id})')
    except ValueError as e:
        print(error(str(e)))


def handle_complete_task(service: TodoService) -> None:
    """Handle marking a task as complete.

    Args:
        service: TodoService instance
    """
    id_str = input("Enter task ID to mark as complete: ").strip()
    is_valid, task_id = validate_id(id_str)

    if not is_valid:
        print(error("Task ID must be a number."))
        return

    try:
        was_newly_completed = service.complete_task(task_id)
        task = service.repository.get_by_id(task_id)

        if was_newly_completed:
            print(success("Task marked as complete!"))
        else:
            print(info("Task is already marked as complete."))

        if task:
            print(f'Task: "{task.title}" (ID: {task.id})')
    except ValueError as e:
        print(error(str(e)))


def handle_exit() -> None:
    """Display farewell message and exit."""
    print("\n=================================")
    print("Thank you for using TODO APP!")
    print("Reminder: Your tasks are stored in memory only.")
    print("All data will be lost when you close this application.")
    print("Goodbye!")
    print("=================================\n")
