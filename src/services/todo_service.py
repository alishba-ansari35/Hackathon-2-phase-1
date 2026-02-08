"""
TodoService handles all business logic for todo operations.

This service implements the contract defined in the feature specification,
providing methods for all required todo operations (CRUD + mark complete).
"""
from typing import List
from ..models.todo import TodoList, TodoItem


class TodoService:
    """
    Business logic layer for todo operations.

    Manages the TodoList and provides methods for all required operations.
    """

    def __init__(self):
        """Initialize the TodoService with an empty TodoList."""
        self._todo_list = TodoList()

    def add_todo(self, description: str) -> TodoItem:
        """
        Creates a new todo item with the provided description.

        Args:
            description (str): Text description of the todo item (1-1000 characters)

        Returns:
            TodoItem: TodoItem object with generated ID and default values

        Precondition:
            - description must not be empty or whitespace-only

        Postcondition:
            - New TodoItem is created with unique ID
            - TodoItem has completed=False by default
            - TodoItem is added to the TodoList

        Raises:
            ValueError: If description is invalid
        """
        return self._todo_list.add_item(description)

    def get_todo(self, todo_id: str) -> TodoItem:
        """
        Retrieves an existing todo item by its ID.

        Args:
            todo_id (str): Unique identifier of the todo item

        Returns:
            TodoItem: TodoItem object if found

        Precondition:
            - todo_id must exist in the TodoList

        Postcondition:
            - Returns the corresponding TodoItem

        Raises:
            KeyError: If todo_id does not exist
        """
        return self._todo_list.get_item(todo_id)

    def update_todo(self, todo_id: str, new_description: str) -> TodoItem:
        """
        Updates the description of an existing todo item.

        Args:
            todo_id (str): Unique identifier of the todo item
            new_description (str): New text description (1-1000 characters)

        Returns:
            TodoItem: Updated TodoItem object

        Precondition:
            - todo_id must exist in the TodoList
            - new_description must not be empty or whitespace-only

        Postcondition:
            - TodoItem's description is updated

        Raises:
            KeyError: If todo_id does not exist
            ValueError: If new_description is invalid
        """
        return self._todo_list.update_item(todo_id, new_description)

    def delete_todo(self, todo_id: str) -> bool:
        """
        Removes a todo item from the TodoList.

        Args:
            todo_id (str): Unique identifier of the todo item

        Returns:
            bool: True if item was successfully deleted, False otherwise

        Precondition:
            - todo_id must exist in the TodoList

        Postcondition:
            - TodoItem is removed from the TodoList

        Raises:
            KeyError: If todo_id does not exist
        """
        return self._todo_list.delete_item(todo_id)

    def mark_todo_completed(self, todo_id: str) -> TodoItem:
        """
        Marks a todo item as completed.

        Args:
            todo_id (str): Unique identifier of the todo item

        Returns:
            TodoItem: Updated TodoItem object with completed=True

        Precondition:
            - todo_id must exist in the TodoList

        Postcondition:
            - TodoItem's completed attribute is set to True

        Raises:
            KeyError: If todo_id does not exist
        """
        return self._todo_list.mark_complete(todo_id)

    def get_all_todos(self) -> List[TodoItem]:
        """
        Retrieves all todo items in the TodoList.

        Returns:
            List[TodoItem]: List of all TodoItem objects

        Precondition:
            - None

        Postcondition:
            - Returns a list of all TodoItems (empty list if none exist)

        Raises:
            None
        """
        return self._todo_list.get_all_items()

    def get_pending_todos(self) -> List[TodoItem]:
        """
        Retrieves only incomplete todo items.

        Returns:
            List[TodoItem]: List of TodoItem objects with completed=False

        Precondition:
            - None

        Postcondition:
            - Returns a list of incomplete TodoItems

        Raises:
            None
        """
        return self._todo_list.get_pending_items()

    def get_completed_todos(self) -> List[TodoItem]:
        """
        Retrieves only completed todo items.

        Returns:
            List[TodoItem]: List of TodoItem objects with completed=True

        Precondition:
            - None

        Postcondition:
            - Returns a list of completed TodoItems

        Raises:
            None
        """
        return self._todo_list.get_completed_items()