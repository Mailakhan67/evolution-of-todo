"""Command functions for the Todo app."""

from typing import Optional
from .models import Task
from .storage import tasks, get_task_by_id


def add_task(title: str, description: Optional[str] = None) -> Task:
    """Add a new task with the given title and description."""
    # Generate a unique ID for the new task
    if tasks:
        new_id = max(task.id for task in tasks) + 1
    else:
        new_id = 1

    task = Task(id=new_id, title=title, description=description)
    tasks.append(task)
    return task


def view_tasks() -> None:
    """Display all tasks with their ID, title, and status."""
    if not tasks:
        print("No tasks found.")
        return

    print("\nCurrent Tasks:")
    print("-" * 50)
    for task in tasks:
        status_indicator = "X" if task.status == 'completed' else "O"
        print(f"{status_indicator} [{task.id}] {task.title} - {task.status}")
        if task.description:
            print(f"    Description: {task.description}")
    print("-" * 50)


def delete_task(task_id: int) -> bool:
    """Remove a task by its ID. Returns True if successful, False otherwise."""
    task = get_task_by_id(task_id)
    if task:
        tasks.remove(task)
        return True
    return False


def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
    """Update a task's details. Returns True if successful, False otherwise."""
    task = get_task_by_id(task_id)
    if task:
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return True
    return False


def mark_complete(task_id: int, completed: bool = True) -> bool:
    """Toggle a task's completion status. Returns True if successful, False otherwise."""
    task = get_task_by_id(task_id)
    if task:
        task.status = 'completed' if completed else 'pending'
        return True
    return False


def show_help() -> None:
    """Display help information with available commands."""
    print("\nTodo Console App Help")
    print("=" * 30)
    print("Available commands:")
    print("  1. Add Task     - Add a new task")
    print("  2. View Tasks   - Display all tasks")
    print("  3. Delete Task  - Remove a task by ID")
    print("  4. Update Task  - Modify task details")
    print("  5. Mark Complete- Toggle task completion status")
    print("  6. Help         - Show this help message")
    print("  0. Exit         - Quit the application")
    print("\nShort commands:")
    print("  a/add    - Add Task")
    print("  v/view   - View Tasks")
    print("  d/delete - Delete Task")
    print("  u/update - Update Task")
    print("  c/complete - Mark Complete")
    print("  h/help   - Help")
    print("  q/quit   - Exit")
    print("=" * 30)