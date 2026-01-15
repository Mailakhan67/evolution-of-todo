# Specification: View Tasks

## 1. Feature Overview
Implements functionality to display all tasks in the in-memory storage with their details.

## 2. User Stories & Acceptance Criteria
- As a user, I want to see all my tasks with their ID, title, and status
- As a system, I need to format the task display in a user-friendly way
- As a developer, I need a function that prints all tasks to the console

## 3. Functional Requirements
- FR-001: System MUST provide a view_tasks function
- FR-002: view_tasks function MUST print all tasks in the storage
- FR-003: Each task MUST be displayed with its ID, title, and status
- FR-004: If a task has a description, it MUST be displayed as well
- FR-005: If no tasks exist, a message indicating this MUST be displayed
- FR-006: Completed tasks SHOULD be visually distinguished from pending tasks

## 4. Non-Functional Requirements
- Clean, readable output format
- Efficient traversal of the task list
- Proper handling of empty storage

## 5. Technical Design
- File: src/todo_app/commands.py
- Function: view_tasks() -> None
- Display format: Visual indicator for status, ID, title, and description if present

## 6. Implementation Tasks
1. Import tasks list from storage module
2. Define view_tasks function with no parameters
3. Check if tasks list is empty and print appropriate message
4. Iterate through all tasks and print their details
5. Use visual indicators to distinguish completed tasks
6. Print descriptions if they exist

## 7. Test Cases (manual console tests)
- Call view_tasks when storage is empty
- Call view_tasks with multiple tasks of different statuses
- Verify proper formatting of output
- Verify completed tasks are visually distinguished

## 8. Integration Notes
- Depends on storage implementation
- Called from main menu when user selects "View Tasks"