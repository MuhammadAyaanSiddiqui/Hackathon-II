"""Main entry point for the Todo Console Application."""
import sys
import io

# Set UTF-8 encoding for console output (Windows compatibility)
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from src.repository.todo_repository import TodoRepository
from src.services.todo_service import TodoService
from src.cli.menu import (
    display_menu,
    get_menu_choice,
    handle_add_task,
    handle_view_tasks,
    handle_update_task,
    handle_delete_task,
    handle_complete_task,
    handle_exit
)


def main():
    """Main application loop."""
    # Initialize repository and service
    repository = TodoRepository()
    service = TodoService(repository)

    # Main loop
    while True:
        try:
            display_menu()
            choice = get_menu_choice()

            if choice is None:
                continue

            if choice == 1:
                handle_add_task(service)
            elif choice == 2:
                handle_view_tasks(service)
            elif choice == 3:
                handle_update_task(service)
            elif choice == 4:
                handle_delete_task(service)
            elif choice == 5:
                handle_complete_task(service)
            elif choice == 6:
                handle_exit()
                break

        except KeyboardInterrupt:
            print("\n")
            handle_exit()
            break
        except Exception as e:
            print(f"\n[ERROR] An unexpected error occurred: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()
