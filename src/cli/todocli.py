#!/usr/bin/env python3
"""
CLI Todo Application - A command-line interface todo application
that saves all data in memory and provides basic CRUD operations.
"""

import sys
import argparse
from datetime import datetime
from typing import List, Optional, Dict
import json


class Task:
    """Represents a single todo task"""

    def __init__(self, task_id: int, title: str, completed: bool = False,
                 priority: str = "normal", category: str = "general",
                 due_date: Optional[str] = None):
        self.id = task_id
        self.title = title
        self.completed = completed
        self.priority = priority  # high, normal, low
        self.category = category  # work, personal, general
        self.due_date = due_date
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.updated_at = self.created_at

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'completed': self.completed,
            'priority': self.priority,
            'category': self.category,
            'due_date': self.due_date,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }


class TaskManager:
    """Manages all todo tasks in memory"""

    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, priority: str = "normal",
                 category: str = "general", due_date: Optional[str] = None) -> Task:
        """Add a new task to the list"""
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            task_id=self.next_id,
            title=title.strip(),
            priority=priority.lower(),
            category=category.lower(),
            due_date=due_date
        )
        self.tasks.append(task)
        self.next_id += 1
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False

    def update_task(self, task_id: int, title: Optional[str] = None,
                    completed: Optional[bool] = None,
                    priority: Optional[str] = None,
                    category: Optional[str] = None,
                    due_date: Optional[str] = None) -> bool:
        """Update a task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                if title is not None:
                    task.title = title.strip()
                if completed is not None:
                    task.completed = completed
                if priority is not None:
                    task.priority = priority.lower()
                if category is not None:
                    task.category = category.lower()
                if due_date is not None:
                    task.due_date = due_date
                task.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                return True
        return False

    def toggle_completion(self, task_id: int) -> bool:
        """Toggle the completion status of a task"""
        for task in self.tasks:
            if task.id == task_id:
                task.completed = not task.completed
                task.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                return True
        return False

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return self.tasks

    def search_tasks(self, keyword: str) -> List[Task]:
        """Search tasks by keyword in title"""
        keyword = keyword.lower()
        return [task for task in self.tasks if keyword in task.title.lower()]

    def filter_by_status(self, completed: Optional[bool]) -> List[Task]:
        """Filter tasks by completion status"""
        if completed is None:
            return self.tasks
        return [task for task in self.tasks if task.completed == completed]

    def filter_by_priority(self, priority: str) -> List[Task]:
        """Filter tasks by priority"""
        return [task for task in self.tasks if task.priority == priority.lower()]

    def filter_by_category(self, category: str) -> List[Task]:
        """Filter tasks by category"""
        return [task for task in self.tasks if task.category == category.lower()]

    def sort_tasks(self, by: str, reverse: bool = False) -> List[Task]:
        """Sort tasks by various criteria"""
        if by == "id":
            return sorted(self.tasks, key=lambda x: x.id, reverse=reverse)
        elif by == "title":
            return sorted(self.tasks, key=lambda x: x.title.lower(), reverse=reverse)
        elif by == "priority":
            priority_order = {"high": 3, "normal": 2, "low": 1}
            return sorted(self.tasks, key=lambda x: priority_order.get(x.priority, 0), reverse=reverse)
        elif by == "status":
            return sorted(self.tasks, key=lambda x: x.completed, reverse=reverse)
        elif by == "category":
            return sorted(self.tasks, key=lambda x: x.category, reverse=reverse)
        elif by == "created":
            return sorted(self.tasks, key=lambda x: x.created_at, reverse=reverse)
        else:
            return self.tasks


def display_tasks(tasks: List[Task]):
    """Display a list of tasks in a formatted way"""
    if not tasks:
        print("No tasks added yet.")
        return

    print(f"\n{'ID':<3} {'Title':<30} {'Status':<10} {'Priority':<10} {'Category':<12} {'Due Date':<12}")
    print("-" * 80)

    for task in tasks:
        status = "✓" if task.completed else "○"
        title = task.title[:27] + "..." if len(task.title) > 30 else task.title
        print(f"{task.id:<3} {title:<30} {status:<10} {task.priority:<10} {task.category:<12} {task.due_date or 'None':<12}")


def create_parser():
    """Create and configure the argument parser"""
    parser = argparse.ArgumentParser(description="CLI Todo Application")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', nargs='+', help='Task title')
    add_parser.add_argument('--priority', choices=['high', 'normal', 'low'], default='normal', help='Task priority')
    add_parser.add_argument('--category', default='general', help='Task category')
    add_parser.add_argument('--due', help='Due date (YYYY-MM-DD)')

    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('--status', choices=['all', 'completed', 'pending'], default='all', help='Filter by status')
    list_parser.add_argument('--priority', choices=['high', 'normal', 'low'], help='Filter by priority')
    list_parser.add_argument('--category', help='Filter by category')
    list_parser.add_argument('--sort', choices=['id', 'title', 'priority', 'status', 'category', 'created'],
                            default='id', help='Sort by field')
    list_parser.add_argument('--reverse', action='store_true', help='Reverse sort order')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('id', type=int, help='Task ID to delete')

    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark a task as complete/incomplete')
    complete_parser.add_argument('id', type=int, help='Task ID to toggle')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('id', type=int, help='Task ID to update')
    update_parser.add_argument('--title', help='New title')
    update_parser.add_argument('--priority', choices=['high', 'normal', 'low'], help='New priority')
    update_parser.add_argument('--category', help='New category')
    update_parser.add_argument('--due', help='New due date')

    # Search command
    search_parser = subparsers.add_parser('search', help='Search tasks by keyword')
    search_parser.add_argument('keyword', help='Keyword to search for')

    # Help command
    subparsers.add_parser('help', help='Show this help message')

    return parser


def main():
    """Main entry point for the CLI application"""
    parser = create_parser()

    # If no arguments provided, show help
    if len(sys.argv) == 1:
        parser.print_help()
        return

    args = parser.parse_args()

    # Initialize task manager
    task_manager = TaskManager()

    # Load existing tasks from file if it exists
    # Note: Since this is an in-memory app, this is just for demonstration
    # In a real implementation, you'd want to load from file

    try:
        if args.command == 'add':
            title = ' '.join(args.title)
            task = task_manager.add_task(title, args.priority, args.category, args.due)
            print(f"Added task: '{task.title}' with ID {task.id}")

        elif args.command == 'list':
            tasks = task_manager.get_all_tasks()

            # Apply filters
            if args.status == 'completed':
                tasks = task_manager.filter_by_status(True)
            elif args.status == 'pending':
                tasks = task_manager.filter_by_status(False)

            if args.priority:
                tasks = task_manager.filter_by_priority(args.priority)

            if args.category:
                tasks = task_manager.filter_by_category(args.category)

            # Apply sorting
            tasks = task_manager.sort_tasks(args.sort, args.reverse)

            display_tasks(tasks)

        elif args.command == 'delete':
            if task_manager.delete_task(args.id):
                print(f"Deleted task with ID {args.id}")
            else:
                print(f"Task with ID {args.id} not found")

        elif args.command == 'complete':
            if task_manager.toggle_completion(args.id):
                task = next((t for t in task_manager.get_all_tasks() if t.id == args.id), None)
                if task:
                    status = "completed" if task.completed else "pending"
                    print(f"Task {args.id} marked as {status}")
            else:
                print(f"Task with ID {args.id} not found")

        elif args.command == 'update':
            updated = task_manager.update_task(
                args.id,
                title=args.title,
                priority=args.priority,
                category=args.category,
                due_date=args.due
            )
            if updated:
                print(f"Updated task with ID {args.id}")
            else:
                print(f"Task with ID {args.id} not found")

        elif args.command == 'search':
            tasks = task_manager.search_tasks(args.keyword)
            print(f"Search results for '{args.keyword}':")
            display_tasks(tasks)

        elif args.command == 'help' or args.command is None:
            parser.print_help()

        else:
            print(f"Unknown command: {args.command}")
            parser.print_help()

    except ValueError as e:
        print(f"Error: {str(e)}")
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")


if __name__ == "__main__":
    main()