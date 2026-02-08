# Data Model: Console Todo Application

## Domain Entities

### TodoItem
**Description**: Represents a single todo task in the system

**Fields**:
- `id`: str - Unique identifier for the todo item (UUID or sequential string)
- `description`: str - Text content describing the todo task
- `completed`: bool - Boolean indicating completion status (default: False)
- `created_at`: datetime - Timestamp when the item was created

**Validation Rules**:
- `id` must be unique across all items
- `description` must not be empty or whitespace only
- `completed` must be a boolean value
- `created_at` must be a valid datetime object

**State Transitions**:
- `pending` → `completed` when marked complete
- `completed` → `pending` when marked incomplete (if this feature is needed)

### TodoList
**Description**: Collection of TodoItem objects with CRUD operations

**Fields**:
- `items`: dict[str, TodoItem] - Dictionary mapping item IDs to TodoItem objects

**Operations**:
- `add_item(description: str)` → TodoItem: Creates and adds a new todo item
- `get_item(item_id: str)` → TodoItem: Retrieves an existing item
- `update_item(item_id: str, new_description: str)` → TodoItem: Updates item description
- `delete_item(item_id: str)` → bool: Removes an item from the list
- `mark_complete(item_id: str)` → TodoItem: Marks an item as completed
- `get_all_items()` → list[TodoItem]: Returns all items in the collection
- `get_pending_items()` → list[TodoItem]: Returns only incomplete items
- `get_completed_items()` → list[TodoItem]: Returns only completed items

## Relationships

- `TodoList` contains zero-to-many `TodoItem` instances
- Each `TodoItem` belongs to exactly one `TodoList` instance
- `TodoItem.id` serves as the foreign key linking to the `TodoList.items` dictionary

## Constraints

- All item IDs must be unique within a single TodoList
- No duplicate descriptions allowed (optional - may be configurable)
- Items cannot be retrieved after deletion
- Completed items remain in storage but are marked as complete

## Validation Rules

- TodoItem descriptions must be between 1 and 1000 characters
- IDs must follow UUID format or sequential numeric format
- Operations must fail gracefully when referencing non-existent items
- All operations must maintain data integrity and consistency