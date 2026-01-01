import json
import os
from typing import List, Optional
from .models import Task

class TodoManager:
    def __init__(self, storage_path: str = "tasks.json"):
        self.storage_path = storage_path
        self._tasks: List[Task] = []
        self._next_id: int = 1
        self._load()

    def _load(self):
        if not os.path.exists(self.storage_path):
            return
        try:
            with open(self.storage_path, 'r') as f:
                data = json.load(f)
                self._tasks = [Task(**task) for task in data.get("tasks", [])]
                self._next_id = data.get("next_id", 1)
        except (json.JSONDecodeError, IOError):
            pass

    def _save(self):
        data = {
            "tasks": [
                {"id": t.id, "description": t.description, "is_completed": t.is_completed}
                for t in self._tasks
            ],
            "next_id": self._next_id
        }
        with open(self.storage_path, 'w') as f:
            json.dump(data, f, indent=2)

    def add_task(self, description: str) -> Task:
        """Adds a new task to the list."""
        if not description.strip():
            raise ValueError("Task description cannot be empty")
        task = Task(id=self._next_id, description=description)
        self._tasks.append(task)
        self._next_id += 1
        self._save()
        return task

    def list_tasks(self) -> List[Task]:
        """Returns all tasks."""
        return self._tasks

    def complete_task(self, task_id: int) -> bool:
        """Marks a task as completed. Returns True if successful."""
        for task in self._tasks:
            if task.id == task_id:
                task.is_completed = True
                self._save()
                return True
        return False

    def update_task(self, task_id: int, description: str) -> bool:
        """Updates a task description. Returns True if successful."""
        if not description.strip():
            raise ValueError("Task description cannot be empty")
        for task in self._tasks:
            if task.id == task_id:
                task.description = description
                self._save()
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task. Returns True if successful."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks.pop(i)
                self._save()
                return True
        return False
  