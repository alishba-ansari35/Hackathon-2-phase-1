"""
Unit tests for TodoItem model.

Tests the functionality and validation of the TodoItem data model.
"""
import pytest
from datetime import datetime
from src.models.todo import TodoItem


def test_todo_item_creation():
    """Test creating a TodoItem with valid parameters."""
    description = "Buy groceries"
    todo = TodoItem(id="1", description=description)

    assert todo.id == "1"
    assert todo.description == description
    assert todo.completed is False
    assert isinstance(todo.created_at, datetime)


def test_todo_item_default_completion_status():
    """Test that TodoItem has completed=False by default."""
    todo = TodoItem(id="1", description="Test item")

    assert todo.completed is False


def test_todo_item_creation_with_completion_status():
    """Test creating a TodoItem with explicit completion status."""
    todo = TodoItem(id="1", description="Test item", completed=True)

    assert todo.completed is True


def test_empty_description_validation():
    """Test that TodoItem raises ValueError for empty description."""
    with pytest.raises(ValueError, match="cannot be empty"):
        TodoItem(id="1", description="")


def test_whitespace_only_description_validation():
    """Test that TodoItem raises ValueError for whitespace-only description."""
    with pytest.raises(ValueError, match="cannot be empty"):
        TodoItem(id="1", description="   ")


def test_long_description_validation():
    """Test that TodoItem raises ValueError for descriptions exceeding 1000 characters."""
    long_description = "a" * 1001

    with pytest.raises(ValueError, match="cannot exceed 1000"):
        TodoItem(id="1", description=long_description)


def test_valid_long_description():
    """Test that TodoItem accepts descriptions up to 1000 characters."""
    valid_description = "a" * 1000
    todo = TodoItem(id="1", description=valid_description)

    assert todo.description == valid_description


def test_created_at_auto_assignment():
    """Test that TodoItem automatically assigns a created_at timestamp."""
    todo = TodoItem(id="1", description="Test item")

    assert isinstance(todo.created_at, datetime)


def test_created_at_explicit_assignment():
    """Test that TodoItem can accept an explicit created_at value."""
    custom_time = datetime(2023, 1, 1, 12, 0, 0)
    todo = TodoItem(id="1", description="Test item", created_at=custom_time)

    assert todo.created_at == custom_time