"""
Task model for the Todo Console Application
Defines the structure and behavior of a task entity
"""
from typing import Optional
from dataclasses import dataclass, field


@dataclass
class Task:
    """
    Represents a task in the todo application
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __str__(self) -> str:
        """
        String representation of a task for display purposes
        """
        status = "Complete" if self.completed else "Incomplete"
        desc = f"\n  Description: {self.description}" if self.description else ""
        return f"ID: {self.id}\n  Title: {self.title}{desc}\n  Status: {status}"