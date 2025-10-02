"""
Storage Module - Handles data persistence using JSON
"""

import json
import os
from pathlib import Path
from typing import List, Dict


class Storage:
    """Handles task data persistence to JSON file"""

    def __init__(self, data_file: str = None):
        """
        Initialize storage with data file path

        Args:
            data_file: Path to JSON data file (default: ~/.great_thing/tasks.json)
        """
        if data_file is None:
            data_dir = Path.home() / '.great_thing'
            data_dir.mkdir(exist_ok=True)
            data_file = data_dir / 'tasks.json'

        self.data_file = Path(data_file)

    def load_tasks(self) -> List[Dict]:
        """
        Load tasks from storage

        Returns:
            List of task dictionaries
        """
        if not self.data_file.exists():
            return []

        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('tasks', [])
        except (json.JSONDecodeError, IOError) as e:
            # If file is corrupted or unreadable, return empty list
            # and log the error
            print(f"Warning: Could not load tasks from {self.data_file}: {e}")
            return []

    def save_tasks(self, tasks: List[Dict]) -> None:
        """
        Save tasks to storage

        Args:
            tasks: List of task dictionaries to save

        Raises:
            IOError: If file cannot be written
        """
        # Ensure directory exists
        self.data_file.parent.mkdir(parents=True, exist_ok=True)

        data = {
            'tasks': tasks,
            'version': '1.0'
        }

        # Write to temporary file first, then rename (atomic operation)
        temp_file = self.data_file.with_suffix('.tmp')

        try:
            with open(temp_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            # Atomic rename
            temp_file.replace(self.data_file)

        except IOError as e:
            # Clean up temp file if it exists
            if temp_file.exists():
                temp_file.unlink()
            raise IOError(f"Failed to save tasks: {e}")

    def clear_tasks(self) -> None:
        """
        Clear all tasks from storage
        """
        if self.data_file.exists():
            self.data_file.unlink()

    def export_tasks(self, export_path: str) -> None:
        """
        Export tasks to a different file

        Args:
            export_path: Path to export file

        Raises:
            IOError: If export fails
        """
        tasks = self.load_tasks()
        export_file = Path(export_path)

        try:
            with open(export_file, 'w', encoding='utf-8') as f:
                json.dump({'tasks': tasks}, f, indent=2, ensure_ascii=False)
        except IOError as e:
            raise IOError(f"Failed to export tasks: {e}")

    def import_tasks(self, import_path: str, merge: bool = False) -> None:
        """
        Import tasks from a file

        Args:
            import_path: Path to import file
            merge: If True, merge with existing tasks; if False, replace

        Raises:
            IOError: If import fails
            ValueError: If import file is invalid
        """
        import_file = Path(import_path)

        if not import_file.exists():
            raise IOError(f"Import file not found: {import_path}")

        try:
            with open(import_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                imported_tasks = data.get('tasks', [])
        except (json.JSONDecodeError, IOError) as e:
            raise ValueError(f"Invalid import file: {e}")

        if merge:
            existing_tasks = self.load_tasks()
            # Adjust IDs to avoid conflicts
            if existing_tasks:
                max_id = max(t['id'] for t in existing_tasks)
                for task in imported_tasks:
                    task['id'] = max_id + 1
                    max_id += 1
                existing_tasks.extend(imported_tasks)
                self.save_tasks(existing_tasks)
            else:
                self.save_tasks(imported_tasks)
        else:
            self.save_tasks(imported_tasks)
