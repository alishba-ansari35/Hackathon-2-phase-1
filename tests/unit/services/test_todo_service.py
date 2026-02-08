"""
Unit tests for TodoService.

Tests the functionality of the TodoService business logic layer.
"""
import pytest
from src.services.todo_service import TodoService
from src.models.todo import TodoItem


def test_add_todo_creates_new_item():
    """Test that add_todo creates a new TodoItem with correct properties."""
    service = TodoService()
    description = "Test todo item"

    result = service.add_todo(description)

    assert isinstance(result, TodoItem)
    assert result.description == description
    assert result.completed is False
    assert result.id is not None
    assert len(result.id) > 0


def test_add_todo_adds_to_storage():
    """Test that add_todo adds the item to internal storage."""
    service = TodoService()
    description = "Test todo item"

    result = service.add_todo(description)

    # Verify the item can be retrieved from storage
    retrieved = service.get_todo(result.id)
    assert retrieved.id == result.id
    assert retrieved.description == result.description
    assert retrieved.completed == result.completed


def test_add_todo_empty_description_raises_error():
    """Test that add_todo raises ValueError for empty description."""
    service = TodoService()

    with pytest.raises(ValueError, match="cannot be empty"):
        service.add_todo("")


def test_add_todo_whitespace_description_raises_error():
    """Test that add_todo raises ValueError for whitespace-only description."""
    service = TodoService()

    with pytest.raises(ValueError, match="cannot be empty"):
        service.add_todo("   ")


def test_add_todo_long_description_raises_error():
    """Test that add_todo raises ValueError for descriptions over 1000 characters."""
    service = TodoService()
    long_description = "a" * 1001

    with pytest.raises(ValueError, match="cannot exceed 1000"):
        service.add_todo(long_description)


def test_get_todo_returns_correct_item():
    """Test that get_todo returns the correct item."""
    service = TodoService()
    description = "Test item"

    added_item = service.add_todo(description)
    retrieved_item = service.get_todo(added_item.id)

    assert retrieved_item.id == added_item.id
    assert retrieved_item.description == added_item.description
    assert retrieved_item.completed == added_item.completed


def test_get_todo_nonexistent_id_raises_error():
    """Test that get_todo raises KeyError for non-existent IDs."""
    service = TodoService()

    with pytest.raises(KeyError, match="does not exist"):
        service.get_todo("non-existent-id")


def test_get_all_todos_initially_empty():
    """Test that get_all_todos returns empty list initially."""
    service = TodoService()

    result = service.get_all_todos()

    assert result == []


def test_get_all_todos_after_addition():
    """Test that get_all_todos returns all added items."""
    service = TodoService()
    desc1 = "First item"
    desc2 = "Second item"

    item1 = service.add_todo(desc1)
    item2 = service.add_todo(desc2)

    result = service.get_all_todos()

    assert len(result) == 2
    assert item1 in result
    assert item2 in result


def test_get_pending_todos():
    """Test that get_pending_todos returns only pending items."""
    service = TodoService()

    # Add some pending items
    pending1 = service.add_todo("Pending 1")
    pending2 = service.add_todo("Pending 2")

    # Mark one as complete
    service.mark_todo_completed(pending1.id)

    pending_todos = service.get_pending_todos()

    # Should only contain pending2
    assert len(pending_todos) == 1
    assert pending2 in pending_todos
    assert pending1 not in pending_todos


def test_get_completed_todos():
    """Test that get_completed_todos returns only completed items."""
    service = TodoService()

    # Add some items
    item1 = service.add_todo("Item 1")
    item2 = service.add_todo("Item 2")

    # Mark one as complete
    service.mark_todo_completed(item1.id)

    completed_todos = service.get_completed_todos()

    # Should only contain item1
    assert len(completed_todos) == 1
    assert item1 in completed_todos
    assert item2 not in completed_todos


def test_update_todo_changes_description():
    """Test that update_todo modifies the item's description."""
    service = TodoService()
    original_desc = "Original description"
    updated_desc = "Updated description"

    item = service.add_todo(original_desc)
    updated_item = service.update_todo(item.id, updated_desc)

    assert updated_item.description == updated_desc

    # Also verify it's updated in storage
    retrieved = service.get_todo(item.id)
    assert retrieved.description == updated_desc


def test_update_todo_nonexistent_id_raises_error():
    """Test that update_todo raises KeyError for non-existent IDs."""
    service = TodoService()

    with pytest.raises(KeyError, match="does not exist"):
        service.update_todo("non-existent-id", "new description")


def test_update_todo_empty_description_raises_error():
    """Test that update_todo raises ValueError for empty descriptions."""
    service = TodoService()
    item = service.add_todo("Original description")

    with pytest.raises(ValueError, match="cannot be empty"):
        service.update_todo(item.id, "")


def test_update_todo_whitespace_description_raises_error():
    """Test that update_todo raises ValueError for whitespace-only descriptions."""
    service = TodoService()
    item = service.add_todo("Original description")

    with pytest.raises(ValueError, match="cannot be empty"):
        service.update_todo(item.id, "   ")


def test_mark_todo_completed_sets_flag():
    """Test that mark_todo_completed sets the completed flag to True."""
    service = TodoService()
    item = service.add_todo("Test item")

    assert item.completed is False

    completed_item = service.mark_todo_completed(item.id)

    assert completed_item.completed is True

    # Also verify it's updated in storage
    retrieved = service.get_todo(item.id)
    assert retrieved.completed is True


def test_mark_todo_completed_nonexistent_id_raises_error():
    """Test that mark_todo_completed raises KeyError for non-existent IDs."""
    service = TodoService()

    with pytest.raises(KeyError, match="does not exist"):
        service.mark_todo_completed("non-existent-id")


def test_delete_todo_removes_item():
    """Test that delete_todo removes the item from storage."""
    service = TodoService()
    item = service.add_todo("Test item")

    result = service.delete_todo(item.id)

    assert result is True

    # Verify the item no longer exists
    with pytest.raises(KeyError, match="does not exist"):
        service.get_todo(item.id)


def test_delete_todo_nonexistent_id_returns_false():
    """Test that delete_todo returns False for non-existent IDs."""
    service = TodoService()

    result = service.delete_todo("non-existent-id")

    assert result is False