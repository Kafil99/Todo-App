# CLI Todo Application

A simple command-line interface (CLI) todo application that stores all data in memory. This application provides basic task management functionality through text commands.

## Features

- **Add tasks**: Add new todo items with titles
- **Delete tasks**: Remove tasks by their ID
- **List tasks**: View all tasks with their status
- **Search tasks**: Find tasks by keyword in the title
- **Filter tasks**: Show only completed or pending tasks
- **Mark as complete**: Update task completion status

## Installation

No installation required! This is a Python script that can be run directly.

Requirements:
- Python 3.x

## Usage

### Available Commands

- `add <task_title>` - Add a new task
- `delete <task_id>` - Delete a task by ID
- `list` - List all tasks
- `search <keyword>` - Search tasks by keyword
- `filter <status>` - Filter by status (completed/pending)
- `complete <task_id>` - Mark task as complete
- `help` - Show help message
- `exit` - Exit the application

### Examples

Add a new task:
```bash
python todo.py add "Buy groceries"
```

List all tasks:
```bash
python todo.py list
```

Delete a task (assuming task ID 1):
```bash
python todo.py delete 1
```

Search for tasks containing "grocery":
```bash
python todo.py search grocery
```

Filter to show only pending tasks:
```bash
python todo.py filter pending
```

Mark a task as complete:
```bash
python todo.py complete 1
```

Show help:
```bash
python todo.py help
```

## Memory Storage

All tasks are stored in memory, meaning:
- Data is not persisted between application restarts
- All data is cleared when the application exits
- Perfect for temporary task management needs

## Limitations

- Data is stored in memory only (not persistent)
- No advanced features like due dates, categories, or priorities (can be added in future versions)

## License

This is a simple utility application for demonstration purposes.