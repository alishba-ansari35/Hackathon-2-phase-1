"""
Contract tests for TodoService.

These tests validate that the TodoService follows the expected contract
as defined in the feature specification and design documents.
"""
import pytest
from datetime import datetime
from src.services.todo_service import TodoService
from src.models.todo import TodoItem


def test_add_todo_contract():
    """
    Contract test for add_todo method.

    Validates:
    - Parameters: description (str) with 1-1000 characters
    - Returns: TodoItem object with generated ID and default values
    - Precondition: description must not be empty or whitespace-only
    - Postcondition: New TodoItem is created with unique ID, completed=False, added to storage
    - Exceptions: ValueError if description is invalid
    """
    service = TodoService()
    description = "Test todo item"

    # Execute the method
    result = service.add_todo(description)

    # Validate return type
    assert isinstance(result, TodoItem)

    # Validate postconditions
    assert result.description == description
    assert result.completed is False
    assert result.id is not None and result.id != ""
    assert len(result.created_at.isoformat()) > 0  # Check that timestamp was set

    # Validate that item is stored (postcondition)
    retrieved = service.get_todo(result.id)
    assert retrieved.id == result.id


def test_add_todo_empty_description_contract():
    """Validate that add_todo raises ValueError for empty description (precondition)."""
    service = TodoService()

    with pytest.raises(ValueError):
        service.add_todo("")


def test_add_todo_whitespace_description_contract():
    """Validate that add_todo raises ValueError for whitespace-only description (precondition)."""
    service = TodoService()

    with pytest.raises(ValueError):
        service.add_todo("   ")


def test_add_todo_long_description_contract():
    """Validate that add_todo raises ValueError for descriptions over 1000 characters (validation)."""
    service = TodoService()
    long_description = "a" * 1001

    with pytest.raises(ValueError):
        service.add_todo(long_description)


def test_get_todo_contract():
    """
    Contract test for get_todo method.

    Validates:
    - Parameters: todo_id (str) - unique identifier
    - Returns: TodoItem object if found
    - Precondition: todo_id must exist in the TodoList
    - Postcondition: Returns the corresponding TodoItem
    - Exceptions: KeyError if todo_id does not exist
    """
    service = TodoService()
    original_desc = "Test item"

    # Setup: Add an item to get
    added_item = service.add_todo(original_desc)

    # Execute the method
    result = service.get_todo(added_item.id)

    # Validate return type and values
    assert isinstance(result, TodoItem)
    assert result.id == added_item.id
    assert result.description == original_desc
    assert result.completed is False


def test_get_todo_nonexistent_contract():
    """Validate that get_todo raises KeyError for non-existent todo_id (precondition)."""
    service = TodoService()

    with pytest.raises(KeyError):
        service.get_todo("non-existent-id")


def test_update_todo_contract():
    """
    Contract test for update_todo method.

    Validates:
    - Parameters: todo_id (str), new_description (str) with 1-1000 characters
    - Returns: Updated TodoItem object
    - Precondition: todo_id must exist, new_description must not be empty/whitespace
    - Postcondition: TodoItem's description is updated
    - Exceptions: KeyError if todo_id doesn't exist, ValueError if new_description invalid
    """
    service = TodoService()
    original_desc = "Original description"
    new_desc = "Updated description"

    # Setup: Add an item to update
    added_item = service.add_todo(original_desc)

    # Execute the method
    result = service.update_todo(added_item.id, new_desc)

    # Validate return type and updated value
    assert isinstance(result, TodoItem)
    assert result.id == added_item.id
    assert result.description == new_desc
    assert result.completed == added_item.completed  # Should not change completion status


def test_update_todo_nonexistent_contract():
    """Validate that update_todo raises KeyError for non-existent todo_id (precondition)."""
    service = TodoService()

    with pytest.raises(KeyError):
        service.update_todo("non-existent-id", "new description")


def test_update_todo_invalid_description_contract():
    """Validate that update_todo raises ValueError for invalid new_description (precondition)."""
    service = TodoService()
    item = service.add_todo("Original")

    with pytest.raises(ValueError):
        service.update_todo(item.id, "")  # Empty description


def test_delete_todo_contract():
    """
    Contract test for delete_todo method.

    Validates:
    - Parameters: todo_id (str) - unique identifier
    - Returns: True if item was successfully deleted, False otherwise
    - Precondition: todo_id must exist in the TodoList
    - Postcondition: TodoItem is removed from the TodoList
    - Exceptions: KeyError if todo_id does not exist (though method should return False instead)
    """
    service = TodoService()
    item = service.add_todo("Test item")

    # Execute the method
    result = service.delete_todo(item.id)

    # Validate return value
    assert result is True

    # Validate postcondition: item is removed from storage
    with pytest.raises(KeyError):
        service.get_todo(item.id)


def test_delete_todo_nonexistent_contract():
    """Validate that delete_todo returns False for non-existent todo_id."""
    service = TodoService()

    result = service.delete_todo("non-existent-id")

    # Should return False, not raise an exception
    assert result is False


def test_mark_todo_completed_contract():
    """
    Contract test for mark_todo_completed method.

    Validates:
    - Parameters: todo_id (str) - unique identifier
    - Returns: Updated TodoItem object with completed=True
    - Precondition: todo_id must exist in the TodoList
    - Postcondition: TodoItem's completed attribute is set to True
    - Exceptions: KeyError if todo_id does not exist
    """
    service = TodoService()
    item = service.add_todo("Test item")

    # Verify initial state
    assert item.completed is False

    # Execute the method
    result = service.mark_todo_completed(item.id)

    # Validate return type and updated status
    assert isinstance(result, TodoItem)
    assert result.id == item.id
    assert result.completed is True


def test_mark_todo_completed_nonexistent_contract():
    """Validate that mark_todo_completed raises KeyError for non-existent todo_id (precondition)."""
    service = TodoService()

    with pytest.raises(KeyError):
        service.mark_todo_completed("non-existent-id")


def test_get_all_todos_contract():
    """
    Contract test for get_all_todos method.

    Validates:
    - Returns: List of all TodoItem objects
    - Precondition: None
    - Postcondition: Returns list of all TodoItems (empty if none exist)
    - Exceptions: None
    """
    service = TodoService()

    # Test with empty list
    result = service.get_all_todos()
    assert result == []
    assert isinstance(result, list)

    # Add items and test again
    item1 = service.add_todo("Item 1")
    item2 = service.add_todo("Item 2")

    result = service.get_all_todos()

    assert len(result) == 2
    assert isinstance(result, list)
    assert item1 in result
    assert item2 in result


def test_get_pending_todos_contract():
    """
    Contract test for get_pending_todos method.

    Validates:
    - Returns: List of TodoItem objects with completed=False
    - Precondition: None
    - Postcondition: Returns list of incomplete TodoItems
    - Exceptions: None
    """
    service = TodoService()

    # Add some items
    item1 = service.add_todo("Pending item 1")
    item2 = service.add_todo("Pending item 2")
    completed_item = service.add_todo("Completed item")

    # Mark one as completed
    service.mark_todo_completed(completed_item.id)

    result = service.get_pending_todos()

    # Should only return the pending items
    assert len(result) == 2
    assert item1 in result
    assert item2 in result
    assert completed_item not in result


def test_get_completed_todos_contract():
    """
    Contract test for get_completed_todos method.

    Validates:
    - Returns: List of TodoItem objects with completed=True
    - Precondition: None
    - Postcondition: Returns list of completed TodoItems
    - Exceptions: None
    """
    service = TodoService()

    # Add some items
    pending_item1 = service.add_todo("Pending item 1")
    pending_item2 = service.add_todo("Pending item 2")
    completed_item1 = service.add_todo("Completed item 1")
    completed_item2 = service.add_todo("Completed item 2")

    # Mark some as completed
    service.mark_todo_completed(completed_item1.id)
    service.mark_todo_completed(completed_item2.id)

    result = service.get_completed_todos()

    # Should only return the completed items
    assert len(result) == 2
    assert completed_item1 in result
    assert completed_item2 in result
    assert pending_item1 not in result
    assert pending_item2 not in result