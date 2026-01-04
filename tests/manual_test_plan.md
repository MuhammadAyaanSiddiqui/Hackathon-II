# Manual Test Plan: In-Memory Todo Console Application

**Feature**: 001-todo-console-app
**Created**: 2026-01-04
**Purpose**: Comprehensive manual testing checklist for Phase I

## Test Environment

- **Python Version**: 3.13+
- **Platform**: Cross-platform (Windows, macOS, Linux)
- **Execution**: Run `python main.py` from repository root

## Test Categories

### 1. Happy Path Tests

**Objective**: Verify all core operations work with valid inputs

#### Test 1.1: Add Tasks
- [ ] Launch application with `python main.py`
- [ ] Select option 1 (Add Task)
- [ ] Enter title: "Buy groceries"
- [ ] **Expected**: Success message with ID: 1
- [ ] Repeat with: "Call dentist" → ID: 2
- [ ] Repeat with: "Finish homework" → ID: 3
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 1.2: View All Tasks
- [ ] Select option 2 (View All Tasks)
- [ ] **Expected**: Table showing 3 tasks (IDs 1-3, all "Pending")
- [ ] Verify correct titles displayed
- [ ] Verify summary: "Total: 3 tasks (0 completed, 3 pending)"
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 1.3: Mark Task Complete
- [ ] Select option 5 (Mark Task Complete)
- [ ] Enter ID: 2
- [ ] **Expected**: Success message "Task marked as complete!"
- [ ] Select option 2 to view
- [ ] **Expected**: Task 2 shows "Completed", others "Pending"
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 1.4: Update Task
- [ ] Select option 3 (Update Task)
- [ ] Enter ID: 1
- [ ] Enter new title: "Buy groceries and milk"
- [ ] **Expected**: Success message with updated title
- [ ] Select option 2 to view
- [ ] **Expected**: Task 1 shows new title, still "Pending"
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 1.5: Delete Task
- [ ] Select option 4 (Delete Task)
- [ ] Enter ID: 3
- [ ] **Expected**: Success message with deleted task details
- [ ] Select option 2 to view
- [ ] **Expected**: Only tasks 1 and 2 visible
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 1.6: Exit Application
- [ ] Select option 6 (Exit)
- [ ] **Expected**: Farewell message with data loss reminder
- [ ] **Expected**: Application terminates cleanly
- [ ] **Result**: ✅ PASS / ❌ FAIL

---

### 2. Edge Case Tests

**Objective**: Verify proper handling of boundary conditions

#### Test 2.1: Empty Task List
- [ ] Launch application (fresh start)
- [ ] Select option 2 (View All Tasks)
- [ ] **Expected**: "No tasks found. Your todo list is empty."
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 2.2: Empty Title
- [ ] Select option 1 (Add Task)
- [ ] Press Enter without typing (empty string)
- [ ] **Expected**: Error "Task title cannot be empty"
- [ ] Try with only spaces: "   "
- [ ] **Expected**: Same error message
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 2.3: Non-Existent Task ID
- [ ] Add task with ID 1
- [ ] Select option 3 (Update Task)
- [ ] Enter ID: 99
- [ ] **Expected**: Error "Task with ID 99 not found"
- [ ] Repeat for Delete (option 4) with ID 99
- [ ] **Expected**: Same error
- [ ] Repeat for Complete (option 5) with ID 99
- [ ] **Expected**: Same error
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 2.4: Invalid Task ID (Non-Numeric)
- [ ] Select option 3 (Update Task)
- [ ] Enter ID: "abc"
- [ ] **Expected**: Error "Task ID must be a number"
- [ ] Repeat for Delete with ID: "xyz"
- [ ] Repeat for Complete with ID: "!@#"
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 2.5: Invalid Menu Choice
- [ ] At main menu, enter: 0
- [ ] **Expected**: Error "Invalid choice. Please enter a number between 1 and 6."
- [ ] Try: 7
- [ ] **Expected**: Same error
- [ ] Try: "abc"
- [ ] **Expected**: Same error
- [ ] Try: Empty (just Enter)
- [ ] **Expected**: Same error
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 2.6: Mark Already-Completed Task
- [ ] Add task, mark it complete (ID 1)
- [ ] Select option 5 again with ID: 1
- [ ] **Expected**: Info message "Task is already marked as complete."
- [ ] Select option 2 to view
- [ ] **Expected**: Task still shows "Completed"
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 2.7: Special Characters in Title
- [ ] Add task with title: "Test @#$%^&* symbols!"
- [ ] **Expected**: Task added successfully
- [ ] View tasks
- [ ] **Expected**: Title displays correctly with symbols
- [ ] **Result**: ✅ PASS / ❌ FAIL

---

### 3. Error Recovery Tests

**Objective**: Verify application doesn't crash and returns to menu

#### Test 3.1: Invalid Input Recovery
- [ ] Enter invalid menu choice (e.g., "abc")
- [ ] **Expected**: Error message, menu redisplays
- [ ] **Expected**: No crash, no Python traceback
- [ ] Enter valid choice (e.g., 1)
- [ ] **Expected**: Application continues normally
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 3.2: Keyboard Interrupt (Ctrl+C)
- [ ] At main menu, press Ctrl+C
- [ ] **Expected**: Farewell message displays
- [ ] **Expected**: Application exits gracefully
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 3.3: Sequential Operations After Error
- [ ] Trigger error (e.g., invalid ID)
- [ ] Immediately perform valid operation (add task)
- [ ] **Expected**: Valid operation succeeds
- [ ] **Result**: ✅ PASS / ❌ FAIL

---

### 4. Performance Tests

**Objective**: Verify operations complete within specified time

#### Test 4.1: Application Launch Time (SC-007)
- [ ] Time from `python main.py` to menu display
- [ ] **Expected**: < 3 seconds
- [ ] **Actual Time**: _____ seconds
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 4.2: Add Task Time (SC-001)
- [ ] Time from selecting option 1 to confirmation message
- [ ] Include typing time for title
- [ ] **Expected**: < 10 seconds
- [ ] **Actual Time**: _____ seconds
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 4.3: View Tasks Time (SC-002)
- [ ] Add 5-10 tasks
- [ ] Time from selecting option 2 to complete display
- [ ] **Expected**: < 5 seconds
- [ ] **Actual Time**: _____ seconds
- [ ] **Result**: ✅ PASS / ❌ FAIL

---

### 5. Usability Tests

**Objective**: Verify user can understand and use the application

#### Test 5.1: Menu Clarity (SC-005)
- [ ] Show menu to someone unfamiliar with the app
- [ ] Ask: "What does each option do?"
- [ ] **Expected**: User can explain all 6 options without documentation
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 5.2: Error Message Clarity
- [ ] Trigger various errors (empty title, invalid ID, etc.)
- [ ] **Expected**: All error messages are clear and actionable
- [ ] **Expected**: No technical jargon or Python errors shown
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 5.3: Confirmation Feedback
- [ ] Perform each operation (add, update, delete, complete)
- [ ] **Expected**: Each shows clear success message
- [ ] **Expected**: User knows what happened
- [ ] **Result**: ✅ PASS / ❌ FAIL

---

### 6. Data Integrity Tests

**Objective**: Verify data remains consistent throughout session

#### Test 6.1: ID Uniqueness
- [ ] Add 10 tasks
- [ ] View all tasks
- [ ] **Expected**: IDs are 1, 2, 3, ..., 10 (no duplicates, sequential)
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 6.2: Task Persistence During Session (SC-006)
- [ ] Add 3 tasks
- [ ] Perform various operations (view, update, complete)
- [ ] View tasks again
- [ ] **Expected**: All tasks still present with correct data
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 6.3: Update Preservation
- [ ] Add task (ID 1, "Original")
- [ ] Mark as complete
- [ ] Update title to "Modified"
- [ ] View tasks
- [ ] **Expected**: ID still 1, title "Modified", status "Completed"
- [ ] **Result**: ✅ PASS / ❌ FAIL

#### Test 6.4: Delete Integrity
- [ ] Add tasks with IDs 1, 2, 3
- [ ] Delete ID 2
- [ ] View tasks
- [ ] **Expected**: Only tasks 1 and 3 visible
- [ ] **Expected**: Tasks 1 and 3 unchanged
- [ ] **Result**: ✅ PASS / ❌ FAIL

---

### 7. Session Boundary Tests

**Objective**: Verify in-memory constraint is enforced

#### Test 7.1: Data Loss on Exit
- [ ] Add 5 tasks
- [ ] Select option 6 (Exit)
- [ ] Restart application: `python main.py`
- [ ] Select option 2 (View All Tasks)
- [ ] **Expected**: "No tasks found. Your todo list is empty."
- [ ] **Result**: ✅ PASS / ❌ FAIL

---

## Test Summary

**Total Test Cases**: 28
**Passed**: _____
**Failed**: _____
**Pass Rate**: _____%

## Critical Bugs Found

| Test Case | Description | Severity | Status |
|-----------|-------------|----------|--------|
| | | | |

## Notes

- All tests should be run on a fresh application start unless specified
- Time tests may vary by system performance
- Document any unexpected behavior in Notes section

---

**Test Completed By**: _________________
**Date**: _________________
**Python Version**: _________________
**Platform**: _________________
