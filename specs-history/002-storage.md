# Specification: In-Memory Storage

## 1. Feature Overview
Implements global in-memory storage for tasks using a simple list structure.

## 2. User Stories & Acceptance Criteria
- As a system, I need to store tasks in memory for the duration of the application run
- As a developer, I need a simple way to access and manipulate stored tasks
- As a user, I expect my tasks to persist during the current session

## 3. Functional Requirements
- FR-001: System MUST maintain a global list of Task objects
- FR-002: System MUST provide a function to retrieve a task by its ID
- FR-003: get_task_by_id function MUST return the Task if found or None if not found
- FR-004: Storage MUST be accessible from all command functions

## 4. Non-Functional Requirements
- Fast retrieval of tasks by ID
- Memory-efficient storage
- Thread-safe access (though not required for console app)

## 5. Technical Design
- File: src/todo_app/storage.py
- Global variable: tasks as List[Task]
- Function: get_task_by_id(task_id: int) -> Optional[Task]

## 6. Implementation Tasks
1. Import List and Optional from typing module
2. Import Task from models module
3. Create global tasks variable as empty list
4. Implement get_task_by_id function
5. Return Task if found or None if not found

## 7. Test Cases (manual console tests)
- Add tasks to the global list
- Retrieve tasks by ID using get_task_by_id
- Attempt to retrieve non-existent task IDs
- Verify global accessibility of the tasks list

## 8. Integration Notes
- Used by all command functions that need to access or modify tasks
- Referenced by models.py for type definitions