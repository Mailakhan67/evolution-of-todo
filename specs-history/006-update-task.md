# Specification: Update Task

## 1. Feature Overview
Implements functionality to modify existing tasks' details (title and/or description) by their ID.

## 2. User Stories & Acceptance Criteria
- As a user, I want to update the details of my existing tasks
- As a system, I need to validate that the task exists before updating
- As a developer, I need a function that returns success/failure status

## 3. Functional Requirements
- FR-001: System MUST provide an update_task function
- FR-002: update_task function MUST accept a task_id parameter of type int
- FR-003: update_task function MUST accept an optional title parameter of type str | None
- FR-004: update_task function MUST accept an optional description parameter of type str | None
- FR-005: update_task function MUST return a boolean indicating success/failure
- FR-006: If the task exists, its properties MUST be updated as specified and function returns True
- FR-007: If the task does not exist, function MUST return False
- FR-008: If a parameter is None, the corresponding property MUST remain unchanged

## 4. Non-Functional Requirements
- Fast lookup and update of tasks
- Safe operation that doesn't corrupt storage
- Proper error handling without crashing the application

## 5. Technical Design
- File: src/todo_app/commands.py
- Function: update_task(task_id: int, title: str | None = None, description: str | None = None) -> bool
- Implementation: Use get_task_by_id to check existence, then update properties if provided

## 6. Implementation Tasks
1. Import get_task_by_id from storage module
2. Define update_task function with required parameters
3. Use get_task_by_id to check if task exists
4. If task exists, update title if provided (not None)
5. If task exists, update description if provided (not None)
6. Return True if task was updated, False otherwise

## 7. Test Cases (manual console tests)
- Update an existing task's title only
- Update an existing task's description only
- Update an existing task's title and description
- Attempt to update a non-existing task and verify function returns False
- Verify the task properties are properly updated
- Verify function doesn't crash with invalid IDs

## 8. Integration Notes
- Depends on storage implementation and get_task_by_id function
- Called from main menu when user selects "Update Task"