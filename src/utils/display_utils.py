"""
Utility functions for the Todo Console Application
"""
from typing import List
from src.models.task import Task


def format_task_list(tasks: List[Task]) -> str:
    """
    Format a list of tasks for display
    """
    if not tasks:
        return "No tasks found."

    formatted_tasks = []
    for task in tasks:
        status = "X" if task.completed else "O"
        desc = f"\n  Description: {task.description}" if task.description else ""
        formatted_task = f"[{status}] [{task.id}] {task.title}{desc}"
        formatted_tasks.append(formatted_task)

    return "\n".join(formatted_tasks)


def format_single_task(task: Task) -> str:
    """
    Format a single task for display
    """
    return str(task)