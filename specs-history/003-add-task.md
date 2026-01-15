# Specification: Add Task

## 1. Feature Overview
Implements functionality to add new tasks to the in-memory storage with title and optional description.

## 2. User Stories & Acceptance Criteria
- As a user, I want to add new tasks with a title and optional description
- As a system, I need to assign unique IDs to new tasks
- As a developer, I need a function that returns the created task

## 3. Functional Requirements
- FR-001: System MUST provide an add_task function
- FR-002: add_task function MUST accept a title parameter of type str
- FR-003: add_task function MUST accept an optional description parameter of type str | None
- FR-004: add_task function MUST generate a unique ID for the new task
- FR-005: add_task function MUST return the newly created Task object
- FR-006: New tasks MUST have status set to 'pending' by default

## 4. Non-Functional Requirements
- Efficient ID generation that ensures uniqueness
- Fast addition to storage
- Proper error handling for invalid inputs

## 5. Technical Design
- File: src/todo_app/commands.py
- Function: add_task(title: str, description: str | None = None) -> Task
- ID generation: Use max ID in storage + 1, or 1 if storage is empty

## 6. Implementation Tasks
1. Import Task from models module
2. Import tasks list and get_task_by_id from storage module
3. Define add_task function with required parameters
4. Implement ID generation logic
5. Create new Task instance with generated ID
6. Add task to global tasks list
7. Return the created task

## 7. Test Cases (manual console tests)
- Add a task with title only
- Add a task with title and description
- Verify unique ID assignment
- Verify task is stored in the global list
- Verify returned task matches what was stored

## 8. Integration Notes
- Depends on Task model and storage implementation
- Called from main menu when user selects "Add Task"