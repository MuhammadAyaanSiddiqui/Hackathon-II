# Quickstart Guide: In-Memory Todo Console Application

**Feature**: 001-todo-console-app
**Created**: 2026-01-04
**Purpose**: User-facing guide for running and using the Todo application

## Overview

The In-Memory Todo Console Application is a simple command-line tool for managing your daily tasks. Add tasks, view your list, mark items complete, update descriptions, or delete tasks - all from your terminal.

**Important**: This application stores all data in memory only. Your tasks will be lost when you exit the program.

## Prerequisites

- Python 3.13 or higher installed on your system
- Terminal/Command Prompt access

## Installation

1. **Clone or download the project**:
   ```bash
   git clone <repository-url>
   cd Hackathon-II
   ```

2. **Verify Python version**:
   ```bash
   python --version
   # Should show Python 3.13.x or higher
   ```

3. **No dependencies to install**:
   - This app uses only Python's standard library
   - No `pip install` required

## Running the Application

### Start the Application

```bash
python main.py
```

You'll see the main menu:

```
=================================
    TODO APPLICATION MENU
=================================

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit

Enter your choice (1-6): _
```

## Basic Usage

### Adding a Task

1. Select option `1` from the menu
2. Enter your task description when prompted
3. Press Enter

**Example**:
```
Enter your choice (1-6): 1
Enter task title: Buy groceries
✓ Task added successfully! (ID: 1)
Task: "Buy groceries"
```

**Tips**:
- Task titles can be any text (letters, numbers, symbols)
- Cannot be empty or just spaces
- Each task gets a unique ID number (1, 2, 3, ...)

### Viewing All Tasks

1. Select option `2` from the menu
2. See your complete task list

**Example (with tasks)**:
```
=================================
       YOUR TODO LIST
=================================

ID | Status    | Task
---+-----------+---------------------------
1  | Pending   | Buy groceries
2  | Completed | Call dentist
3  | Pending   | Finish homework

Total: 3 tasks (1 completed, 2 pending)
```

**Example (empty list)**:
```
No tasks found. Your todo list is empty.
```

### Marking a Task Complete

1. Select option `5` from the menu
2. Enter the task ID (number from the task list)
3. Press Enter

**Example**:
```
Enter your choice (1-6): 5
Enter task ID to mark as complete: 1
✓ Task marked as complete!
Task: "Buy groceries" (ID: 1)
```

**Tips**:
- You can mark an already-completed task again (it stays complete)
- Use option 2 to see task IDs

### Updating a Task

1. Select option `3` from the menu
2. Enter the task ID to update
3. Enter the new task description
4. Press Enter

**Example**:
```
Enter your choice (1-6): 3
Enter task ID to update: 1
Enter new task title: Buy groceries and milk
✓ Task updated successfully!
Updated task: "Buy groceries and milk" (ID: 1)
```

**Tips**:
- The task ID stays the same
- Completion status is preserved

### Deleting a Task

1. Select option `4` from the menu
2. Enter the task ID to delete
3. Press Enter

**Example**:
```
Enter your choice (1-6): 4
Enter task ID to delete: 2
✓ Task deleted successfully!
Deleted task: "Call dentist" (ID: 2)
```

**Tips**:
- Deleted tasks cannot be recovered
- Other task IDs remain unchanged

### Exiting the Application

1. Select option `6` from the menu
2. Application closes with a farewell message

**Example**:
```
Enter your choice (1-6): 6

=================================
Thank you for using TODO APP!
Reminder: Your tasks are stored in memory only.
All data will be lost when you close this application.
Goodbye!
=================================
```

**Remember**: All your tasks will be permanently deleted when you exit!

## Common Scenarios

### Scenario 1: Daily Task Planning

```
1. Start the app: python main.py
2. Add all your tasks for the day
3. View your list to review
4. Throughout the day, mark tasks complete as you finish them
5. View your progress
6. Exit when done (tasks will be cleared)
```

### Scenario 2: Quick Todo List

```
1. Add 3-5 quick tasks
2. Complete them one by one
3. Delete any you decide not to do
4. Exit with a clean slate
```

### Scenario 3: Task Refinement

```
1. Add a task with a rough description
2. As you get more details, update the task title
3. Mark complete when done
```

## Troubleshooting

### Problem: "Invalid choice" error

**Cause**: Entered a number outside 1-6 or non-numeric input

**Solution**: Enter only numbers 1 through 6

**Example**:
```
Enter your choice (1-6): 7
✗ Invalid choice. Please enter a number between 1 and 6.

Enter your choice (1-6): abc
✗ Invalid choice. Please enter a number between 1 and 6.
```

### Problem: "Task with ID X not found"

**Cause**: Entered a task ID that doesn't exist

**Solution**: Use option 2 to view all tasks and their IDs

**Example**:
```
Enter task ID to delete: 99
✗ Error: Task with ID 99 not found.
```

### Problem: "Task title cannot be empty"

**Cause**: Pressed Enter without typing anything, or only entered spaces

**Solution**: Type an actual task description

**Example**:
```
Enter task title:
✗ Error: Task title cannot be empty. Please try again.

Enter task title:
✗ Error: Task title cannot be empty. Please try again.
```

### Problem: "Task ID must be a number"

**Cause**: Entered text instead of a number when asked for task ID

**Solution**: Enter only numeric task IDs (1, 2, 3, etc.)

**Example**:
```
Enter task ID to mark as complete: abc
✗ Error: Task ID must be a number.
```

## Tips and Best Practices

### Effective Task Titles

✅ **Good Examples**:
- "Buy groceries for dinner"
- "Call dentist to reschedule appointment"
- "Finish math homework - Chapter 5"

❌ **Poor Examples**:
- "Task" (too vague)
- "!!!" (not descriptive)
- "        " (empty/whitespace only)

### Workflow Suggestions

1. **Start your day**: Add all tasks at once
2. **Review regularly**: Use "View All" to check progress
3. **Update as needed**: Refine task descriptions
4. **Mark complete**: Track your accomplishments
5. **Clean up**: Delete cancelled or irrelevant tasks

### Remember the Limitations

- ⚠️ **No persistence**: Tasks disappear when you exit
- ⚠️ **Single session**: Can't save and resume later
- ⚠️ **No undo**: Deleted tasks are gone forever
- ⚠️ **No categories**: All tasks in one flat list

## Keyboard Shortcuts

There are no special keyboard shortcuts. All interaction is via:
- Typing menu choices (1-6)
- Typing task IDs (numbers)
- Typing task descriptions (text)
- Pressing Enter to submit

## Performance Expectations

| Action | Expected Time |
|--------|---------------|
| Application startup | < 3 seconds |
| Display menu | < 1 second |
| Add task | < 10 seconds |
| View tasks | < 5 seconds |
| Update task | < 10 seconds |
| Delete task | < 10 seconds |
| Mark complete | < 10 seconds |

*Times include typing and reading output*

## Example Session Walkthrough

Here's a complete example session:

```bash
$ python main.py

=================================
    TODO APPLICATION MENU
=================================

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit

Enter your choice (1-6): 1
Enter task title: Buy groceries
✓ Task added successfully! (ID: 1)
Task: "Buy groceries"

[Menu displays again]

Enter your choice (1-6): 1
Enter task title: Call dentist
✓ Task added successfully! (ID: 2)
Task: "Call dentist"

[Menu displays again]

Enter your choice (1-6): 1
Enter task title: Finish homework
✓ Task added successfully! (ID: 3)
Task: "Finish homework"

[Menu displays again]

Enter your choice (1-6): 2

=================================
       YOUR TODO LIST
=================================

ID | Status    | Task
---+-----------+---------------------------
1  | Pending   | Buy groceries
2  | Pending   | Call dentist
3  | Pending   | Finish homework

Total: 3 tasks (0 completed, 3 pending)

[Menu displays again]

Enter your choice (1-6): 5
Enter task ID to mark as complete: 2
✓ Task marked as complete!
Task: "Call dentist" (ID: 2)

[Menu displays again]

Enter your choice (1-6): 3
Enter task ID to update: 1
Enter new task title: Buy groceries and milk
✓ Task updated successfully!
Updated task: "Buy groceries and milk" (ID: 1)

[Menu displays again]

Enter your choice (1-6): 2

=================================
       YOUR TODO LIST
=================================

ID | Status    | Task
---+-----------+---------------------------
1  | Pending   | Buy groceries and milk
2  | Completed | Call dentist
3  | Pending   | Finish homework

Total: 3 tasks (1 completed, 2 pending)

[Menu displays again]

Enter your choice (1-6): 4
Enter task ID to delete: 3
✓ Task deleted successfully!
Deleted task: "Finish homework" (ID: 3)

[Menu displays again]

Enter your choice (1-6): 2

=================================
       YOUR TODO LIST
=================================

ID | Status    | Task
---+-----------+---------------------------
1  | Pending   | Buy groceries and milk
2  | Completed | Call dentist

Total: 2 tasks (1 completed, 1 pending)

[Menu displays again]

Enter your choice (1-6): 6

=================================
Thank you for using TODO APP!
Reminder: Your tasks are stored in memory only.
All data will be lost when you close this application.
Goodbye!
=================================

$
```

## Getting Help

If you encounter issues:

1. Check this guide's Troubleshooting section
2. Verify Python 3.13+ is installed: `python --version`
3. Ensure you're in the correct directory (where `main.py` is located)
4. Restart the application if it behaves unexpectedly

## What's Next (Future Phases)

This is Phase I of a multi-phase project:

- **Phase II**: Web interface (use in browser)
- **Phase III**: AI chatbot integration
- **Phase IV**: Cloud deployment

For now, enjoy the simple console experience!

---

**Quickstart Guide Status**: ✅ COMPLETE
**Ready for**: `/sp.tasks` command to generate implementation tasks
