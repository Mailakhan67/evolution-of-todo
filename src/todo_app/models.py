from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """Represents a todo task with id, title, description, and status."""
    id: int
    title: str
    description: Optional[str] = None
    status: str = 'pending'  # Can be 'pending', 'completed', etc.