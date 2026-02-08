# Todo Service Contract

## Overview
Contract for the TodoService component that handles all business logic for todo operations.

## Methods

### add_todo(description: str) -> TodoItem
**Description**: Creates a new todo item with the provided description
**Parameters**:
- description (str): Text description of the todo item (1-1000 characters)
**Returns**: TodoItem object with generated ID and default values
**Preconditions**:
- description must not be empty or whitespace-only
**Postconditions**:
- New TodoItem is created with unique ID
- TodoItem has completed=False by default
- TodoItem is added to the TodoList
**Exceptions**:
- ValueError if description is invalid

### get_todo(todo_id: str) -> TodoItem
**Description**: Retrieves an existing todo item by its ID
**Parameters**:
- todo_id (str): Unique identifier of the todo item
**Returns**: TodoItem object if found
**Preconditions**:
- todo_id must exist in the TodoList
**Postconditions**:
- Returns the corresponding TodoItem
**Exceptions**:
- KeyError if todo_id does not exist

### update_todo(todo_id: str, new_description: str) -> TodoItem
**Description**: Updates the description of an existing todo item
**Parameters**:
- todo_id (str): Unique identifier of the todo item
- new_description (str): New text description (1-1000 characters)
**Returns**: Updated TodoItem object
**Preconditions**:
- todo_id must exist in the TodoList
- new_description must not be empty or whitespace-only
**Postconditions**:
- TodoItem's description is updated
**Exceptions**:
- KeyError if todo_id does not exist
- ValueError if new_description is invalid

### delete_todo(todo_id: str) -> bool
**Description**: Removes a todo item from the TodoList
**Parameters**:
- todo_id (str): Unique identifier of the todo item
**Returns**: True if item was successfully deleted, False otherwise
**Preconditions**:
- todo_id must exist in the TodoList
**Postconditions**:
- TodoItem is removed from the TodoList
**Exceptions**:
- KeyError if todo_id does not exist

### mark_todo_completed(todo_id: str) -> TodoItem
**Description**: Marks a todo item as completed
**Parameters**:
- todo_id (str): Unique identifier of the todo item
**Returns**: Updated TodoItem object with completed=True
**Preconditions**:
- todo_id must exist in the TodoList
**Postconditions**:
- TodoItem's completed attribute is set to True
**Exceptions**:
- KeyError if todo_id does not exist

### get_all_todos() -> list[TodoItem]
**Description**: Retrieves all todo items in the TodoList
**Returns**: List of all TodoItem objects
**Preconditions**:
- None
**Postconditions**:
- Returns a list of all TodoItems (empty list if none exist)
**Exceptions**:
- None

### get_pending_todos() -> list[TodoItem]
**Description**: Retrieves only incomplete todo items
**Returns**: List of TodoItem objects with completed=False
**Preconditions**:
- None
**Postconditions**:
- Returns a list of incomplete TodoItems
**Exceptions**:
- None

### get_completed_todos() -> list[TodoItem]
**Description**: Retrieves only completed todo items
**Returns**: List of TodoItem objects with completed=True
**Preconditions**:
- None
**Postconditions**:
- Returns a list of completed TodoItems
**Exceptions**:
- None