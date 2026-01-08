"""
Task Manager service for the Todo Console Application
Handles all business logic for task management operations
"""
import json
import os
from typing import List, Optional
from src.models.task import Task


class TaskManager:
    """
    Service class to manage tasks with JSON persistence
    """
    def __init__(self, data_file="data/tasks.json"):
        self.data_file = data_file
        self.tasks: dict[int, Task] = {}
        self.next_id = 1
        self.load_tasks()

    def load_tasks(self):
        """
        Load tasks from the JSON file
        """
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as file:
                    data = json.load(file)
                    self.next_id = data.get('next_id', 1)
                    for task_data in data.get('tasks', []):
                        task = Task(
                            id=task_data['id'],
                            title=task_data['title'],
                            description=task_data.get('description'),
                            completed=task_data.get('completed', False)
                        )
                        self.tasks[task.id] = task
            except (json.JSONDecodeError, KeyError, TypeError):
                # If there's an error loading the file, start with empty tasks
                self.tasks = {}
                self.next_id = 1
        else:
            # If the file doesn't exist, create the directory and start with empty tasks
            os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
            self.save_tasks()

    def save_tasks(self):
        """
        Save tasks to the JSON file
        """
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        data = {
            'next_id': self.next_id,
            'tasks': [
                {
                    'id': task.id,
                    'title': task.title,
                    'description': task.description,
                    'completed': task.completed
                }
                for task in self.tasks.values()
            ]
        }
        with open(self.data_file, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2, ensure_ascii=False)

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with a unique ID
        """
        if not title or not title.strip():
            raise ValueError("Task title is required")

        task = Task(
            id=self.next_id,
            title=title.strip(),
            description=description.strip() if description else None,
            completed=False
        )
        self.tasks[self.next_id] = task
        self.next_id += 1
        self.save_tasks()  # Save after adding
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks
        """
        return list(self.tasks.values())

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID
        """
        return self.tasks.get(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task's title and/or description
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip() if description else None

        self.save_tasks()  # Save after updating
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            self.save_tasks()  # Save after deletion
            return True
        return False

    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as complete
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            self.save_tasks()  # Save after marking complete
        return task

    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as incomplete
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = False
            self.save_tasks()  # Save after marking incomplete
        return task