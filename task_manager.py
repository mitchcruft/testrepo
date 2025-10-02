"""
Task Manager Module - Core business logic for task management
"""

from datetime import datetime
from typing import List, Dict, Optional


class TaskManager:
    """Manages task operations and business logic"""

    def __init__(self, storage):
        """
        Initialize the TaskManager with a storage backend

        Args:
            storage: Storage instance for data persistence
        """
        self.storage = storage

    def add_task(self, title: str, priority: str = 'medium', tags: List[str] = None) -> Dict:
        """
        Add a new task

        Args:
            title: Task title
            priority: Task priority (low, medium, high)
            tags: Optional list of tags

        Returns:
            Dict containing the created task

        Raises:
            ValueError: If title is empty or priority is invalid
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        if priority not in ['low', 'medium', 'high']:
            raise ValueError("Priority must be 'low', 'medium', or 'high'")

        tasks = self.storage.load_tasks()

        # Generate new ID
        new_id = max([t['id'] for t in tasks], default=0) + 1

        task = {
            'id': new_id,
            'title': title.strip(),
            'priority': priority,
            'status': 'pending',
            'tags': tags or [],
            'created_at': datetime.now().isoformat(),
            'completed_at': None
        }

        tasks.append(task)
        self.storage.save_tasks(tasks)

        return task

    def list_tasks(self, status_filter: str = 'all',
                   priority_filter: Optional[str] = None) -> List[Dict]:
        """
        List tasks with optional filtering

        Args:
            status_filter: Filter by status ('pending', 'completed', 'all')
            priority_filter: Filter by priority ('low', 'medium', 'high')

        Returns:
            List of task dictionaries
        """
        tasks = self.storage.load_tasks()

        # Apply filters
        if status_filter != 'all':
            tasks = [t for t in tasks if t['status'] == status_filter]

        if priority_filter:
            tasks = [t for t in tasks if t['priority'] == priority_filter]

        # Sort by ID descending (newest first)
        tasks.sort(key=lambda x: x['id'], reverse=True)

        return tasks

    def complete_task(self, task_id: int) -> Dict:
        """
        Mark a task as completed

        Args:
            task_id: ID of the task to complete

        Returns:
            Updated task dictionary

        Raises:
            ValueError: If task not found or already completed
        """
        tasks = self.storage.load_tasks()

        task = self._find_task_by_id(tasks, task_id)

        if task['status'] == 'completed':
            raise ValueError(f"Task {task_id} is already completed")

        task['status'] = 'completed'
        task['completed_at'] = datetime.now().isoformat()

        self.storage.save_tasks(tasks)

        return task

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task

        Args:
            task_id: ID of the task to delete

        Raises:
            ValueError: If task not found
        """
        tasks = self.storage.load_tasks()

        task = self._find_task_by_id(tasks, task_id)

        tasks.remove(task)
        self.storage.save_tasks(tasks)

    def get_statistics(self) -> Dict:
        """
        Get task statistics

        Returns:
            Dictionary containing various statistics
        """
        tasks = self.storage.load_tasks()

        total = len(tasks)
        pending = len([t for t in tasks if t['status'] == 'pending'])
        completed = len([t for t in tasks if t['status'] == 'completed'])

        by_priority = {}
        for priority in ['low', 'medium', 'high']:
            by_priority[priority] = len([t for t in tasks if t['priority'] == priority])

        completion_rate = (completed / total * 100) if total > 0 else 0

        return {
            'total': total,
            'pending': pending,
            'completed': completed,
            'completion_rate': completion_rate,
            'by_priority': by_priority
        }

    def _find_task_by_id(self, tasks: List[Dict], task_id: int) -> Dict:
        """
        Find a task by ID

        Args:
            tasks: List of tasks
            task_id: ID to search for

        Returns:
            Task dictionary

        Raises:
            ValueError: If task not found
        """
        for task in tasks:
            if task['id'] == task_id:
                return task

        raise ValueError(f"Task {task_id} not found")
