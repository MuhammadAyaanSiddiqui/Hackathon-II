# CLI Interface Contract: In-Memory Todo Console Application

**Feature**: 001-todo-console-app
**Created**: 2026-01-04
**Purpose**: Define console interface behavior and user interaction patterns

## Overview

This document specifies the command-line interface for the Todo application. It defines menu structure, user prompts, input formats, output formats, and error messages to ensure consistent and user-friendly interaction.

## Main Menu

### Display Format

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

**Requirements**:

- Menu displays after every operation (except Exit)
- Border characters consistent (equals signs)
- Options numbered 1-6
- Clear prompt with valid range
- Cursor waits for input after prompt

## Menu Option 1: Add Task

### Prompt Sequence

```
Enter task title: _
```

### Success Response

```
✓ Task added successfully! (ID: {id})
Task: "{title}"
```

### Error Responses

| Condition | Message |
|-----------|---------|
| Empty title | `✗ Error: Task title cannot be empty. Please try again.` |
| Whitespace-only | `✗ Error: Task title cannot be empty. Please try again.` |

### Example Interaction

```
Enter task title: Buy groceries
✓ Task added successfully! (ID: 1)
Task: "Buy groceries"

[Return to menu]
```

## Menu Option 2: View All Tasks

### Empty List Response

```
No tasks found. Your todo list is empty.
```

### Task List Format (with tasks)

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

**Requirements**:

- Table format with headers
- Status displays as "Completed" or "Pending"
- Tasks in creation order (ID ascending)
- Summary line with counts

### Example Interaction (empty)

```
No tasks found. Your todo list is empty.

[Return to menu]
```

### Example Interaction (with tasks)

```
=================================
       YOUR TODO LIST
=================================

ID | Status    | Task
---+-----------+---------------------------
1  | Pending   | Buy groceries
2  | Completed | Call dentist

Total: 2 tasks (1 completed, 1 pending)

[Return to menu]
```

## Menu Option 3: Update Task

### Prompt Sequence

```
Enter task ID to update: _
Enter new task title: _
```

### Success Response

```
✓ Task updated successfully!
Updated task: "{new_title}" (ID: {id})
```

### Error Responses

| Condition | Message |
|-----------|---------|
| Task ID not found | `✗ Error: Task with ID {id} not found.` |
| Invalid ID (non-numeric) | `✗ Error: Task ID must be a number.` |
| Empty new title | `✗ Error: Task title cannot be empty. Please try again.` |

### Example Interaction (success)

```
Enter task ID to update: 1
Enter new task title: Buy groceries and milk
✓ Task updated successfully!
Updated task: "Buy groceries and milk" (ID: 1)

[Return to menu]
```

### Example Interaction (error)

```
Enter task ID to update: 99
✗ Error: Task with ID 99 not found.

[Return to menu]
```

## Menu Option 4: Delete Task

### Prompt Sequence

```
Enter task ID to delete: _
```

### Success Response

```
✓ Task deleted successfully!
Deleted task: "{title}" (ID: {id})
```

### Error Responses

| Condition | Message |
|-----------|---------|
| Task ID not found | `✗ Error: Task with ID {id} not found.` |
| Invalid ID (non-numeric) | `✗ Error: Task ID must be a number.` |

### Example Interaction (success)

```
Enter task ID to delete: 2
✓ Task deleted successfully!
Deleted task: "Call dentist" (ID: 2)

[Return to menu]
```

### Example Interaction (error)

```
Enter task ID to delete: abc
✗ Error: Task ID must be a number.

[Return to menu]
```

## Menu Option 5: Mark Task Complete

### Prompt Sequence

```
Enter task ID to mark as complete: _
```

### Success Response (first time)

```
✓ Task marked as complete!
Task: "{title}" (ID: {id})
```

### Success Response (already complete)

```
ℹ Task is already marked as complete.
Task: "{title}" (ID: {id})
```

### Error Responses

| Condition | Message |
|-----------|---------|
| Task ID not found | `✗ Error: Task with ID {id} not found.` |
| Invalid ID (non-numeric) | `✗ Error: Task ID must be a number.` |

### Example Interaction (success)

```
Enter task ID to mark as complete: 1
✓ Task marked as complete!
Task: "Buy groceries" (ID: 1)

[Return to menu]
```

### Example Interaction (already complete)

```
Enter task ID to mark as complete: 1
ℹ Task is already marked as complete.
Task: "Buy groceries" (ID: 1)

[Return to menu]
```

## Menu Option 6: Exit

### Exit Sequence

```
=================================
Thank you for using TODO APP!
Reminder: Your tasks are stored in memory only.
All data will be lost when you close this application.
Goodbye!
=================================

[Application terminates]
```

**Requirements**:

- Clear farewell message
- Reminder about data loss (in-memory only)
- Immediate termination (no confirmation needed)

## Invalid Menu Selection

### Error Response

```
✗ Invalid choice. Please enter a number between 1 and 6.

[Menu redisplays]
```

**Triggers**:

- Non-numeric input (e.g., "abc")
- Out-of-range numbers (e.g., 0, 7, 100)
- Empty input (just pressing Enter)

## Input Validation Rules

### Task ID Validation

| Input | Valid? | Parsed Value | Error Message |
|-------|--------|--------------|---------------|
| "1" | Yes | 1 | - |
| "123" | Yes | 123 | - |
| "0" | No | - | "Task ID must be a number." |
| "-5" | No | - | "Task ID must be a number." |
| "abc" | No | - | "Task ID must be a number." |
| "" | No | - | "Task ID must be a number." |

**Implementation Note**: Attempt `int()` conversion. On `ValueError`, display error message.

### Task Title Validation

| Input | Valid? | Error Message |
|-------|--------|---------------|
| "Buy groceries" | Yes | - |
| "123" | Yes | - |
| "!@#$%^" | Yes | - |
| "a" | Yes | - |
| "" | No | "Task title cannot be empty." |
| "   " | No | "Task title cannot be empty." |
| "\t\n" | No | "Task title cannot be empty." |

**Implementation Note**: Use `str.strip()` to check for whitespace-only. If result is empty, reject.

### Menu Choice Validation

| Input | Valid? | Parsed Value | Error Message |
|-------|--------|--------------|---------------|
| "1" | Yes | 1 | - |
| "6" | Yes | 6 | - |
| "0" | No | - | "Invalid choice. Please enter a number between 1 and 6." |
| "7" | No | - | "Invalid choice. Please enter a number between 1 and 6." |
| "abc" | No | - | "Invalid choice. Please enter a number between 1 and 6." |
| "" | No | - | "Invalid choice. Please enter a number between 1 and 6." |

## Error Handling Strategy

### Principle: Never Crash

- All errors result in clear messages
- Application returns to menu after error
- No Python stack traces shown to user
- No `sys.exit()` except on "Exit" option

### Error Recovery Pattern

```
try:
    [operation]
except ValueError as e:
    print(f"✗ Error: {e}")
except Exception as e:
    print("✗ An unexpected error occurred. Please try again.")
finally:
    [return to menu]
```

## Character Encoding

- Use UTF-8 for console output
- Support special characters in task titles (emoji, accents, etc.)
- Fallback to ASCII if UTF-8 unavailable (Windows console compatibility)

## Performance Requirements

| Operation | Max Time | Measurement Point |
|-----------|----------|-------------------|
| Display menu | <1 second | From prior operation to menu display |
| Add task | <5 seconds | From input to confirmation message |
| View tasks | <3 seconds | From selection to display complete |
| Update task | <5 seconds | From ID input to confirmation |
| Delete task | <5 seconds | From ID input to confirmation |
| Mark complete | <5 seconds | From ID input to confirmation |

## Accessibility Considerations

- Clear visual separation (borders, spacing)
- Numbered options (keyboard-only navigation)
- Explicit prompts (no ambiguous inputs)
- Confirmation messages (user knows what happened)
- Error messages (user knows what went wrong)

## Example Full Session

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

Enter your choice (1-6): 1
Enter task title: Buy groceries
✓ Task added successfully! (ID: 1)
Task: "Buy groceries"

=================================
    TODO APPLICATION MENU
=================================
[menu repeats...]

Enter your choice (1-6): 1
Enter task title: Call dentist
✓ Task added successfully! (ID: 2)
Task: "Call dentist"

[menu repeats...]

Enter your choice (1-6): 2

=================================
       YOUR TODO LIST
=================================

ID | Status    | Task
---+-----------+---------------------------
1  | Pending   | Buy groceries
2  | Pending   | Call dentist

Total: 2 tasks (0 completed, 2 pending)

[menu repeats...]

Enter your choice (1-6): 5
Enter task ID to mark as complete: 2
✓ Task marked as complete!
Task: "Call dentist" (ID: 2)

[menu repeats...]

Enter your choice (1-6): 2

=================================
       YOUR TODO LIST
=================================

ID | Status    | Task
---+-----------+---------------------------
1  | Pending   | Buy groceries
2  | Completed | Call dentist

Total: 2 tasks (1 completed, 1 pending)

[menu repeats...]

Enter your choice (1-6): 6

=================================
Thank you for using TODO APP!
Reminder: Your tasks are stored in memory only.
All data will be lost when you close this application.
Goodbye!
=================================
```

---

**CLI Contract Status**: ✅ COMPLETE
**Next Artifact**: quickstart.md
