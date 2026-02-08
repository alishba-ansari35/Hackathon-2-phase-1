# Console Todo Application

A simple, in-memory console-based todo application built with Python.

## Features

- Add new todo items
- View all todo items with completion status
- Mark todo items as complete
- Update todo item descriptions
- Delete todo items
- All data stored in memory only (no persistence)

## Requirements

- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `pip install -e .` or `uv sync` if using UV

## Usage

Run the application with:

```bash
python -m src.main
```

Once the application starts, you can use the following commands:

### Available Commands

- `add <description>` - Add a new todo item
  Example: `add Buy groceries`
- `view` - View all todo items
- `complete <id>` - Mark a todo item as complete
  Example: `complete 1`
- `update <id> <new_description>` - Update a todo item description
  Example: `update 1 Buy groceries and cook dinner`
- `delete <id>` - Delete a todo item
  Example: `delete 1`
- `help` - Show available commands
- `quit` or `exit` - Exit the application

### Example Session

```
> add Buy milk
Todo item added with ID: 12345678
> add Call mom
Todo item added with ID: 87654321
> view
Your Todo List:
--------------------------------------------------
12345678 [ ] Buy milk
87654321 [ ] Call mom
--------------------------------------------------
Total: 2 items

> complete 12345678
Todo item '12345678' marked as complete
> view
Your Todo List:
--------------------------------------------------
12345678 [x] Buy milk
87654321 [ ] Call mom
--------------------------------------------------
Total: 2 items

> quit
Goodbye!
```

## Testing

Run the tests with:

```bash
pytest
```

The project includes:
- Unit tests for models and services
- Contract tests for service interfaces
- Integration tests for CLI functionality

## Architecture

The application follows a layered architecture:

- **Models** (`src/models/`): Domain entities (TodoItem, TodoList)
- **Services** (`src/services/`): Business logic (TodoService)
- **CLI** (`src/cli/`): Console interface (ConsoleUI)
- **Main** (`src/main.py`): Application entry point