#!/usr/bin/env python3
"""
Simple CLI Todo Application - Stores tasks in memory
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
    """Main application loop"""
    app = TodoApp()
    print("Welcome to the CLI Todo Application!")
    print("Type 'help' for available commands or 'exit' to quit.")

    while True:
        try:
            # In a real interactive mode, we would have a prompt here
            # But since this is command line, we'll handle arguments
            if len(sys.argv) > 1:
                command = sys.argv[1].lower()

                if command == 'add':
                    if len(sys.argv) < 3:
                        print("Error: Please provide a task title")
                        print("Usage: python todocli.py add <task_title>")
                        return

                    title = ' '.join(sys.argv[2:])
                    app.add_task(title)

                elif command == 'delete':
                    if len(sys.argv) != 3:
                        print("Error: Please provide a task ID")
                        print("Usage: python todocli.py delete <task_id>")
                        return

                    try:
                        task_id = int(sys.argv[2])
                        app.delete_task(task_id)
                    except ValueError:
                        print("Error: Task ID must be a number")

                elif command == 'list':
                    if len(sys.argv) > 2:
                        print("Usage: python todocli.py list")
                        return
                    app.list_tasks()

                elif command == 'search':
                    if len(sys.argv) < 3:
                        print("Error: Please provide a search keyword")
                        print("Usage: python todocli.py search <keyword>")
                        return

                    keyword = ' '.join(sys.argv[2:])
                    app.search_tasks(keyword)

                elif command == 'filter':
                    if len(sys.argv) != 3:
                        print("Error: Please provide a status (completed/pending)")
                        print("Usage: python todocli.py filter <status>")
                        return

                    status = sys.argv[2].lower()
                    if status not in ['completed', 'pending']:
                        print("Error: Status must be 'completed' or 'pending'")
                        return

                    app.filter_tasks(status)

                elif command == 'complete':
                    if len(sys.argv) != 3:
                        print("Error: Please provide a task ID")
                        print("Usage: python todocli.py complete <task_id>")
                        return

                    try:
                        task_id = int(sys.argv[2])
                        app.complete_task(task_id)
                    except ValueError:
                        print("Error: Task ID must be a number")

                elif command == 'help':
                    print_help()

                elif command in ['exit', 'quit']:
                    print("Goodbye!")
                    return

                else:
                    print(f"Unknown command: {command}")
                    print("Type 'help' for available commands")

                return  # Exit after one command execution

            else:
                # If no command provided, show help
                print_help()
                return

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {str(e)}")
            break


if __name__ == "__main__":
    main()