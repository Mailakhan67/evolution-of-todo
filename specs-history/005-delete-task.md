# Specification: Delete Task

## 1. Feature Overview
Implements functionality to remove tasks from the in-memory storage by their ID.

## 2. User Stories & Acceptance Criteria
- As a user, I want to remove tasks I no longer need
- As a system, I need to validate that the task exists before deletion
- As a developer, I need a function that returns success/failure status

## 3. Functional Requirements
- FR-001: System MUST provide a delete_task function
- FR-002: delete_task function MUST accept a task_id parameter of type int
- FR-003: delete_task function MUST return a boolean indicating success/failure
- FR-004: If the task exists, it MUST be removed from storage and function returns True
- FR-005: If the task does not exist, function MUST return False
- FR-006: The function MUST NOT raise exceptions for invalid IDs

## 4. Non-Functional Requirements
- Fast lookup and removal of tasks
- Safe operation that doesn't corrupt storage
- Proper error handling without crashing the application

## 5. Technical Design
- File: src/todo_app/commands.py
- Function: delete_task(task_id: int) -> bool
- Implementation: Use get_task_by_id to check existence, then remove if found

## 6. Implementation Tasks
1. Import tasks list and get_task_by_id from storage module
2. Define delete_task function with required parameter
3. Use get_task_by_id to check if task exists
4. If task exists, remove it from the tasks list
5. Return True if task was removed, False otherwise

## 7. Test Cases (manual console tests)
- Delete an existing task and verify it's removed
- Attempt to delete a non-existing task and verify function returns False
- Verify the task list is properly updated after deletion
- Verify function doesn't crash with invalid IDs

## 8. Integration Notes
- Depends on storage implementation and get_task_by_id function
- Called from main menu when user selects "Delete Task"