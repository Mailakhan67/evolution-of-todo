# Specification: Task Model

## 1. Feature Overview
Defines the Task dataclass that represents a todo item with id, title, description, and status properties.

## 2. User Stories & Acceptance Criteria
- As a user, I need a standardized way to represent tasks in the system
- As a developer, I need a clear data structure to work with tasks
- As a system, I need consistent task representation across all operations

## 3. Functional Requirements
- FR-001: Task MUST have an id property of type int
- FR-002: Task MUST have a title property of type str
- FR-003: Task MUST have a description property of type str | None
- FR-004: Task MUST have a status property of type str with default value 'pending'
- FR-005: Task SHOULD be represented as a dataclass for simplicity

## 4. Non-Functional Requirements
- Clean, simple data structure
- Easy to instantiate and modify
- Compatible with in-memory storage approach

## 5. Technical Design
- File: src/todo_app/models.py
- Implementation: Use Python dataclass decorator for automatic method generation
- Properties: id (int), title (str), description (str | None), status (str = 'pending')

## 6. Implementation Tasks
1. Import dataclass from dataclasses module
2. Import Optional from typing module
3. Define Task class with @dataclass decorator
4. Add id: int property
5. Add title: str property
6. Add description: Optional[str] = None property
7. Add status: str = 'pending' property

## 7. Test Cases (manual console tests)
- Instantiate a Task with all properties
- Instantiate a Task with only required properties
- Verify default value for status property
- Verify type annotations are correct

## 8. Integration Notes
- Used by all command functions in commands.py
- Stored in the global tasks list in storage.py