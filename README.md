# In-Memory Todo Console Application

**Phase I - Hackathon-II**

A simple command-line Todo application built with Python 3.13+ that stores all tasks in memory. This project demonstrates spec-driven development using Claude Code and Spec-Kit Plus methodology.

## Features

- ✅ Add new tasks
- ✅ View all tasks with status
- ✅ Mark tasks as complete
- ✅ Update task titles
- ✅ Delete tasks
- ✅ Clean console interface

## Requirements

- Python 3.13 or higher
- No external dependencies (uses standard library only)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd Hackathon-II
   ```

2. Verify Python version:
   ```bash
   python --version
   # Should show Python 3.13.x or higher
   ```

## Usage

Run the application:

```bash
python main.py
```

Follow the on-screen menu to manage your tasks:

1. **Add Task** - Create a new todo item
2. **View All Tasks** - See your complete task list
3. **Update Task** - Edit an existing task title
4. **Delete Task** - Remove a task from the list
5. **Mark Task Complete** - Mark a task as done
6. **Exit** - Close the application

## Important Note

⚠️ **Data is stored in memory only** - All tasks will be lost when you exit the application. This is intentional for Phase I.

## Project Structure

```
Hackathon-II/
├── main.py                      # Application entry point
├── src/
│   ├── models/                  # Data models
│   │   └── task.py
│   ├── services/                # Business logic
│   │   └── todo_service.py
│   ├── repository/              # Data storage
│   │   └── todo_repository.py
│   ├── cli/                     # Command-line interface
│   │   ├── menu.py
│   │   └── validators.py
│   └── utils/                   # Utilities
│       └── messages.py
├── tests/                       # Manual test plans
├── specs/                       # Design documents
└── pyproject.toml              # Project configuration
```

## Development

This project follows Spec-Kit Plus methodology:

- **Spec-Driven Development**: All features defined in specifications first
- **Clean Architecture**: Separation of concerns (models, services, repository, CLI)
- **Constitution-Based**: Adheres to project principles (correctness, simplicity, determinism)

See `specs/001-todo-console-app/` for complete specifications and design documents.

## Testing

Manual testing checklist available in `tests/manual_test_plan.md`.

To test the application:
1. Run `python main.py`
2. Execute each menu option with various inputs
3. Verify expected behavior per specification

## Future Phases

- **Phase II**: Web interface
- **Phase III**: AI chatbot integration
- **Phase IV**: Cloud deployment

## License

This project is part of Hackathon-II educational initiative.

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)
