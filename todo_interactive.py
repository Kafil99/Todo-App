#!/usr/bin/env python3
"""
Interactive CLI Todo Application - Stores tasks in memory during session
Supports Add, Delete, List, Search, and Filter operations
"""

import sys
from typing import List, Dict, Any


class TodoApp:
    """Simple in-memory todo application"""

    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title: str) -> int:
        """Add a new task and return its ID"""
        if not title.strip():
            print("Error: Task title cannot be empty")
            return None

        task = {
            'id': self.next_id,
            'title': title.strip(),
            'completed': False
        }

        self.tasks.append(task)
        task_id = self.next_id
        self.next_id += 1

        print(f"Added task: '{task['title']}' with ID: {task_id}")
        return task_id

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        for i, task in enumerate(self.tasks):
            if task['id'] == task_id:
                deleted_title = task['title']
                del self.tasks[i]
                print(f"Deleted task: '{deleted_title}' with ID: {task_id}")
                return True

        print(f"Error: Task with ID {task_id} not found")
        return False

    def list_tasks(self):
        """List all tasks"""
        if not self.tasks:
            print("No tasks added yet.")
            return

        print("\nID  | Title                           | Status")
        print("-" * 55)

        for task in self.tasks:
            status = "Done" if task['completed'] else "Pending"
            title = task['title'][:30]  # Truncate long titles
            print(f"{task['id']:>2}  | {title:<30} | {status}")

    def search_tasks(self, keyword: str):
        """Search tasks by keyword in title"""
        keyword_lower = keyword.lower()
        results = [task for task in self.tasks if keyword_lower in task['title'].lower()]

        if not results:
            print(f"No tasks found containing '{keyword}'")
            return

        print(f"\nSearch results for '{keyword}':")
        print("\nID  | Title                           | Status")
        print("-" * 55)

        for task in results:
            status = "Done" if task['completed'] else "Pending"
            title = task['title'][:30]  # Truncate long titles
            print(f"{task['id']:>2}  | {title:<30} | {status}")

    def filter_tasks(self, status: str):
        """Filter tasks by status"""
        if status.lower() not in ['completed', 'pending']:
            print("Error: Status must be 'completed' or 'pending'")
            return

        is_completed = (status.lower() == 'completed')
        results = [task for task in self.tasks if task['completed'] == is_completed]

        if not results:
            print(f"No {status.lower()} tasks found.")
            return

        print(f"\n{status.capitalize()} tasks:")
        print("\nID  | Title                           | Status")
        print("-" * 55)

        for task in results:
            status_text = "Done" if task['completed'] else "Pending"
            title = task['title'][:30]  # Truncate long titles
            print(f"{task['id']:>2}  | {title:<30} | {status_text}")

    def complete_task(self, task_id: int) -> bool:
        """Mark a task as complete"""
        for task in self.tasks:
            if task['id'] == task_id:
                if task['completed']:
                    print(f"Task {task_id} is already marked as completed")
                else:
                    task['completed'] = True
                    print(f"Marked task {task_id} as completed")
                return True

        print(f"Error: Task with ID {task_id} not found")
        return False


def print_help():
    """Print help information"""
    print("""
Simple CLI Todo Application

Commands:
  add <task_title>              - Add a new task
  delete <task_id>              - Delete a task by ID
  list                          - List all tasks
  search <keyword>              - Search tasks by keyword
  filter <status>               - Filter by status (completed/pending)
  complete <task_id>            - Mark task as complete
  help                          - Show this help message
  exit                          - Exit the application

Examples:
  add Buy groceries
  delete 1
  list
  search grocery
  filter pending
  complete 1
  help
  exit
    """)


def main():
    """Main application loop for interactive mode"""
    app = TodoApp()
    print("Welcome to the Interactive CLI Todo Application!")
    print("Type 'help' for available commands or 'exit' to quit.\n")

    while True:
        try:
            # Get user input
            user_input = input("todo> ").strip()

            if not user_input:
                continue

            parts = user_input.split()
            command = parts[0].lower()

            if command == 'add':
                if len(parts) < 2:
                    print("Error: Please provide a task title")
                    print("Usage: add <task_title>")
                    continue

                title = ' '.join(parts[1:])
                app.add_task(title)

            elif command == 'delete':
                if len(parts) != 2:
                    print("Error: Please provide a task ID")
                    print("Usage: delete <task_id>")
                    continue

                try:
                    task_id = int(parts[1])
                    app.delete_task(task_id)
                except ValueError:
                    print("Error: Task ID must be a number")

            elif command == 'list':
                app.list_tasks()

            elif command == 'search':
                if len(parts) < 2:
                    print("Error: Please provide a search keyword")
                    print("Usage: search <keyword>")
                    continue

                keyword = ' '.join(parts[1:])
                app.search_tasks(keyword)

            elif command == 'filter':
                if len(parts) != 2:
                    print("Error: Please provide a status (completed/pending)")
                    print("Usage: filter <status>")
                    continue

                status = parts[1].lower()
                if status not in ['completed', 'pending']:
                    print("Error: Status must be 'completed' or 'pending'")
                    continue

                app.filter_tasks(status)

            elif command == 'complete':
                if len(parts) != 2:
                    print("Error: Please provide a task ID")
                    print("Usage: complete <task_id>")
                    continue

                try:
                    task_id = int(parts[1])
                    app.complete_task(task_id)
                except ValueError:
                    print("Error: Task ID must be a number")

            elif command == 'help':
                print_help()

            elif command in ['exit', 'quit']:
                print("Goodbye!")
                break

            else:
                print(f"Unknown command: {command}")
                print("Type 'help' for available commands")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {str(e)}")


if __name__ == "__main__":
    # If arguments were provided, run in single-command mode
    if len(sys.argv) > 1:
        # Single command mode for backward compatibility
        app = TodoApp()
        command = sys.argv[1].lower()

        if command == 'add':
            if len(sys.argv) < 3:
                print("Error: Please provide a task title")
                print("Usage: python todo_interactive.py add <task_title>")
                sys.exit(1)

            title = ' '.join(sys.argv[2:])
            app.add_task(title)

        elif command == 'delete':
            if len(sys.argv) != 3:
                print("Error: Please provide a task ID")
                print("Usage: python todo_interactive.py delete <task_id>")
                sys.exit(1)

            try:
                task_id = int(sys.argv[2])
                app.delete_task(task_id)
            except ValueError:
                print("Error: Task ID must be a number")

        elif command == 'list':
            if len(sys.argv) > 2:
                print("Usage: python todo_interactive.py list")
                sys.exit(1)
            app.list_tasks()

        elif command == 'search':
            if len(sys.argv) < 3:
                print("Error: Please provide a search keyword")
                print("Usage: python todo_interactive.py search <keyword>")
                sys.exit(1)

            keyword = ' '.join(sys.argv[2:])
            app.search_tasks(keyword)

        elif command == 'filter':
            if len(sys.argv) != 3:
                print("Error: Please provide a status (completed/pending)")
                print("Usage: python todo_interactive.py filter <status>")
                sys.exit(1)

            status = sys.argv[2].lower()
            if status not in ['completed', 'pending']:
                print("Error: Status must be 'completed' or 'pending'")
                sys.exit(1)

            app.filter_tasks(status)

        elif command == 'complete':
            if len(sys.argv) != 3:
                print("Error: Please provide a task ID")
                print("Usage: python todo_interactive.py complete <task_id>")
                sys.exit(1)

            try:
                task_id = int(sys.argv[2])
                app.complete_task(task_id)
            except ValueError:
                print("Error: Task ID must be a number")

        elif command == 'help':
            print_help()

        elif command in ['exit', 'quit']:
            print("Goodbye!")

        else:
            print(f"Unknown command: {command}")
            print("Type 'help' for available commands")
    else:
        # Run in interactive mode
        main()