"""In-memory storage for tasks."""

from typing import List, Optional
from .models import Task

# Global list to store tasks
tasks: List[Task] = []


def get_task_by_id(task_id: int) -> Optional[Task]:
    """Get a task by its ID."""
    for task in tasks:
        if task.id == task_id:
            return task
    return None