#!/usr/bin/env python3
"""
Great Thing - A beautiful and efficient task management CLI tool
"""

import argparse
import sys
from datetime import datetime
from task_manager import TaskManager
from storage import Storage


def main():
    """Main entry point for the Great Thing CLI application"""
    parser = argparse.ArgumentParser(
        description="Great Thing - A beautiful task management tool",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('--priority', choices=['low', 'medium', 'high'],
                           default='medium', help='Task priority')
    add_parser.add_argument('--tags', nargs='+', help='Task tags')

    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('--status', choices=['pending', 'completed', 'all'],
                            default='all', help='Filter by status')
    list_parser.add_argument('--priority', choices=['low', 'medium', 'high'],
                            help='Filter by priority')

    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark task as completed')
    complete_parser.add_argument('task_id', type=int, help='Task ID to complete')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('task_id', type=int, help='Task ID to delete')

    # Stats command
    subparsers.add_parser('stats', help='Show task statistics')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    # Initialize storage and task manager
    storage = Storage()
    task_manager = TaskManager(storage)

    try:
        if args.command == 'add':
            task = task_manager.add_task(
                title=args.title,
                priority=args.priority,
                tags=args.tags or []
            )
            print(f"✓ Task added successfully! [ID: {task['id']}]")
            print(f"  {task['title']}")

        elif args.command == 'list':
            tasks = task_manager.list_tasks(
                status_filter=args.status,
                priority_filter=args.priority
            )

            if not tasks:
                print("No tasks found.")
                return 0

            print(f"\n{'ID':<5} {'Title':<40} {'Priority':<10} {'Status':<12} {'Created'}")
            print("-" * 90)

            for task in tasks:
                status_icon = "✓" if task['status'] == 'completed' else "○"
                priority_colors = {'low': '🟢', 'medium': '🟡', 'high': '🔴'}
                priority_icon = priority_colors.get(task['priority'], '')

                created_date = datetime.fromisoformat(task['created_at']).strftime('%Y-%m-%d')

                print(f"{task['id']:<5} {task['title']:<40} "
                      f"{priority_icon} {task['priority']:<8} "
                      f"{status_icon} {task['status']:<10} {created_date}")

                if task.get('tags'):
                    print(f"      Tags: {', '.join(task['tags'])}")

            print()

        elif args.command == 'complete':
            task_manager.complete_task(args.task_id)
            print(f"✓ Task {args.task_id} marked as completed!")

        elif args.command == 'delete':
            task_manager.delete_task(args.task_id)
            print(f"✓ Task {args.task_id} deleted!")

        elif args.command == 'stats':
            stats = task_manager.get_statistics()
            print("\n📊 Task Statistics")
            print("=" * 40)
            print(f"Total tasks:       {stats['total']}")
            print(f"Pending:           {stats['pending']}")
            print(f"Completed:         {stats['completed']}")
            print(f"Completion rate:   {stats['completion_rate']:.1f}%")
            print("\nBy Priority:")
            for priority in ['high', 'medium', 'low']:
                count = stats['by_priority'].get(priority, 0)
                print(f"  {priority.capitalize():<8} {count}")
            print()

        return 0

    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
