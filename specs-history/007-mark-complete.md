# Specification: Mark as Complete

## 1. Feature Overview
Implements functionality to toggle the completion status of tasks by their ID.

## 2. User Stories & Acceptance Criteria
- As a user, I want to mark tasks as complete when finished
- As a system, I need to validate that the task exists before updating its status
- As a developer, I need a function that returns success/failure status

## 3. Functional Requirements
- FR-001: System MUST provide a mark_complete function
- FR-002: mark_complete function MUST accept a task_id parameter of type int
- FR-003: mark_complete function MUST accept an optional completed parameter of type bool with default True
- FR-004: mark_complete function MUST return a boolean indicating success/failure
- FR-005: If the task exists, its status MUST be updated to 'completed' if completed=True or 'pending' if completed=False
- FR-006: If the task does not exist, function MUST return False
- FR-007: The function MUST NOT raise exceptions for invalid IDs

## 4. Non-Functional Requirements
- Fast lookup and status update of tasks
- Safe operation that doesn't corrupt storage
- Proper error handling without crashing the application

## 5. Technical Design
- File: src/todo_app/commands.py
- Function: mark_complete(task_id: int, completed: bool = True) -> bool
- Implementation: Use get_task_by_id to check existence, then update status

## 6. Implementation Tasks
1. Import get_task_by_id from storage module
2. Define mark_complete function with required parameters
3. Use get_task_by_id to check if task exists
4. If task exists, update status to 'completed' if completed=True or 'pending' if completed=False
5. Return True if task status was updated, False otherwise

## 7. Test Cases (manual console tests)
- Mark an existing task as complete and verify status change
- Mark an existing task as incomplete and verify status change
- Attempt to mark a non-existing task and verify function returns False
- Verify the task status is properly updated
- Verify function doesn't crash with invalid IDs

## 8. Integration Notes
- Depends on storage implementation and get_task_by_id function
- Called from main menu when user selects "Mark as Complete"