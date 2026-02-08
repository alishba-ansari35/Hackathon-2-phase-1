from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List
import uuid


@dataclass
class TodoItem:
    """
    Represents a single todo task in the system.

    Attributes:
        id (str): Unique identifier for the todo item
        description (str): Text content describing the todo task
        completed (bool): Boolean indicating completion status (default: False)
        created_at (datetime): Timestamp when the item was created
    """
    id: str
    description: str
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Initialize the TodoItem with default values."""
        if self.created_at is None:
            self.created_at = datetime.now()

        # Validate that description is not empty or whitespace only
        if not self.description or not self.description.strip():
            raise ValueError("Todo description cannot be empty or whitespace only")

        # Validate description length (1-1000 characters)
        if len(self.description) > 1000:
            raise ValueError("Todo description cannot exceed 1000 characters")


class TodoList:
    """
    Collection of TodoItem objects with CRUD operations.

    Attributes:
        items (Dict[str, TodoItem]): Dictionary mapping item IDs to TodoItem objects
    """
    def __init__(self):
        """Initialize an empty TodoList."""
        self.items: Dict[str, TodoItem] = {}

    def add_item(self, description: str) -> TodoItem:
        """
        Creates and adds a new todo item to the list.

        Args:
            description (str): Description for the new todo item

        Returns:
            TodoItem: The newly created TodoItem

        Raises:
            ValueError: If the description is invalid
        """
        # Generate a unique ID using UUID
        item_id = str(uuid.uuid4())

        # Create and add the new TodoItem
        todo_item = TodoItem(id=item_id, description=description)
        self.items[item_id] = todo_item

        return todo_item

    def get_item(self, item_id: str) -> TodoItem:
        """
        Retrieves an existing item by its ID.

        Args:
            item_id (str): The ID of the item to retrieve (can be partial match)

        Returns:
            TodoItem: The requested TodoItem

        Raises:
            KeyError: If the item ID does not exist
        """
        # First, try exact match
        if item_id in self.items:
            return self.items[item_id]

        # If no exact match, try partial match
        matching_ids = [id for id in self.items.keys() if id.startswith(item_id)]

        if len(matching_ids) == 1:
            return self.items[matching_ids[0]]
        elif len(matching_ids) == 0:
            raise KeyError(f"Todo item with ID '{item_id}' does not exist")
        else:
            raise KeyError(f"Ambiguous ID '{item_id}'. Multiple matches found: {matching_ids}")

    def update_item(self, item_id: str, new_description: str) -> TodoItem:
        """
        Updates the description of an existing todo item.

        Args:
            item_id (str): The ID of the item to update (can be partial match)
            new_description (str): The new description for the item

        Returns:
            TodoItem: The updated TodoItem

        Raises:
            KeyError: If the item ID does not exist
            ValueError: If the new description is invalid
        """
        # Get the item using the get_item method which supports partial matching
        todo_item = self.get_item(item_id)

        # Validate the new description
        if not new_description or not new_description.strip():
            raise ValueError("Todo description cannot be empty or whitespace only")

        if len(new_description) > 1000:
            raise ValueError("Todo description cannot exceed 1000 characters")

        # Update the description
        todo_item.description = new_description

        return todo_item

    def delete_item(self, item_id: str) -> bool:
        """
        Removes an item from the list.

        Args:
            item_id (str): The ID of the item to delete (can be partial match)

        Returns:
            bool: True if the item was successfully deleted, False otherwise
        """
        try:
            # Get the item using the get_item method which supports partial matching
            item = self.get_item(item_id)
            del self.items[item.id]
            return True
        except KeyError:
            return False

    def mark_complete(self, item_id: str) -> TodoItem:
        """
        Marks an item as completed.

        Args:
            item_id (str): The ID of the item to mark as complete (can be partial match)

        Returns:
            TodoItem: The updated TodoItem with completed=True

        Raises:
            KeyError: If the item ID does not exist
        """
        # Get the item using the get_item method which supports partial matching
        todo_item = self.get_item(item_id)
        todo_item.completed = True

        return todo_item

    def get_all_items(self) -> List[TodoItem]:
        """
        Returns all items in the collection.

        Returns:
            List[TodoItem]: A list of all TodoItem objects in the collection
        """
        return list(self.items.values())

    def get_pending_items(self) -> List[TodoItem]:
        """
        Returns only incomplete items.

        Returns:
            List[TodoItem]: A list of TodoItem objects with completed=False
        """
        return [item for item in self.items.values() if not item.completed]

    def get_completed_items(self) -> List[TodoItem]:
        """
        Returns only completed items.

        Returns:
            List[TodoItem]: A list of TodoItem objects with completed=True
        """
        return [item for item in self.items.values() if item.completed]