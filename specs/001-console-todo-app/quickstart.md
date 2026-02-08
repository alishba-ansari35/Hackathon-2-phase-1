# Quickstart Guide: Console Todo Application

## Prerequisites
- Python 3.13 or higher

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `pip install -e .`

## Running the Application
```bash
python -m src.main
```

## Usage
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

## Development
- Source code located in `src/` directory
- Models in `src/models/`
- Services in `src/services/`
- CLI interface in `src/cli/`
- Tests in `tests/` directory

## Testing
Run tests with: `python -m pytest tests/`