"""Simple test script to verify the Todo Console App functionality."""

# Import all the functions to test them
from src.todo_app.models import Task
from src.todo_app.storage import tasks, get_task_by_id
from src.todo_app.commands import (
    add_task, view_tasks, delete_task, update_task,
    mark_complete, show_help
)

def test_task_creation():
    """Test creating a task."""
    print("Testing task creation...")
    task = add_task("Test Task", "This is a test task")
    assert isinstance(task, Task)
    assert task.title == "Test Task"
    assert task.description == "This is a test task"
    assert task.status == "pending"
    print(f"[OK] Created task with ID {task.id}")


def test_view_tasks():
    """Test viewing tasks."""
    print("\nTesting view tasks...")
    view_tasks()  # This will print the tasks
    print("[OK] Tasks displayed")


def test_update_task():
    """Test updating a task."""
    print("\nTesting task update...")
    # Add another task to update
    task = add_task("Original Title", "Original Description")
    task_id = task.id

    # Update the task
    success = update_task(task_id, "Updated Title", "Updated Description")
    assert success == True

    # Verify the update
    updated_task = get_task_by_id(task_id)
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"
    print(f"[OK] Task {task_id} updated successfully")


def test_mark_complete():
    """Test marking a task as complete."""
    print("\nTesting mark complete...")
    # Add a task to mark as complete
    task = add_task("Task to Complete", "This will be marked complete")
    task_id = task.id

    # Mark as complete
    success = mark_complete(task_id, True)
    assert success == True

    # Verify the status change
    completed_task = get_task_by_id(task_id)
    assert completed_task.status == "completed"
    print(f"[OK] Task {task_id} marked as complete")


def test_delete_task():
    """Test deleting a task."""
    print("\nTesting task deletion...")
    # Add a task to delete
    task = add_task("Task to Delete", "This will be deleted")
    task_id = task.id

    # Delete the task
    success = delete_task(task_id)
    assert success == True

    # Verify the deletion
    deleted_task = get_task_by_id(task_id)
    assert deleted_task is None
    print(f"[OK] Task {task_id} deleted successfully")


def test_help():
    """Test showing help."""
    print("\nTesting help...")
    show_help()  # This will print the help
    print("[OK] Help displayed")


def run_tests():
    """Run all tests."""
    print("Starting Todo Console App tests...\n")

    # Clear any existing tasks
    tasks.clear()

    test_task_creation()
    test_view_tasks()
    test_update_task()
    test_mark_complete()
    test_delete_task()
    test_help()

    print("\n[OK] All tests passed!")


if __name__ == "__main__":
    run_tests()