"""
Integration tests for the CLI application.

Tests the integration between the console UI and the underlying services.
"""
import io
import sys
from unittest.mock import Mock, patch
import pytest
from src.cli.console_ui import ConsoleUI
from src.services.todo_service import TodoService


def test_add_command_creates_todo_item():
    """Integration test: Verify that the 'add' command successfully creates a todo item."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Simulate adding a todo via the command interface
    test_args = ["Buy groceries"]

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_add_command(test_args)

    output = captured_output.getvalue()

    # Verify the command executed successfully
    assert "Todo item added with ID:" in output

    # Verify that an item was actually added to the service
    all_todos = service.get_all_todos()
    assert len(all_todos) == 1
    assert all_todos[0].description == "Buy groceries"


def test_add_command_empty_description_error():
    """Integration test: Verify that the 'add' command handles empty descriptions."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Simulate adding a todo with empty description
    test_args = []  # No description provided

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_add_command(test_args)

    output = captured_output.getvalue()

    # Verify the appropriate error message was shown
    assert "Error: Please provide a description" in output


def test_view_command_shows_todos():
    """Integration test: Verify that the 'view' command displays todo items."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Add some items first
    service.add_todo("First task")
    service.add_todo("Second task")

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_view_command([])

    output = captured_output.getvalue()

    # Verify the command executed successfully and shows the items
    assert "Your Todo List:" in output
    assert "First task" in output
    assert "Second task" in output


def test_view_command_empty_list():
    """Integration test: Verify that the 'view' command handles empty lists."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_view_command([])

    output = captured_output.getvalue()

    # Verify the appropriate message for empty list
    assert "No todo items in the list." in output


def test_complete_command_updates_status():
    """Integration test: Verify that the 'complete' command marks items as complete."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Add an item first
    item = service.add_todo("Incomplete task")

    # Simulate completing the item
    test_args = [item.id]

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_complete_command(test_args)

    output = captured_output.getvalue()

    # Verify the command executed successfully
    assert f"Todo item '{item.id[:8]}' marked as complete" in output

    # Verify that the item was actually marked as complete in the service
    updated_item = service.get_todo(item.id)
    assert updated_item.completed is True


def test_complete_command_invalid_id_error():
    """Integration test: Verify that the 'complete' command handles invalid IDs."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Try to complete an item with an invalid ID
    test_args = ["invalid-id"]

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_complete_command(test_args)

    output = captured_output.getvalue()

    # Verify the appropriate error message was shown
    assert "Error: Todo item with ID 'invalid-id' does not exist" in output


def test_update_command_modifies_description():
    """Integration test: Verify that the 'update' command changes item description."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Add an item first
    item = service.add_todo("Old description")

    # Simulate updating the item
    test_args = [item.id, "New", "description"]

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_update_command(test_args)

    output = captured_output.getvalue()

    # Verify the command executed successfully
    assert f"Todo item '{item.id[:8]}' updated successfully" in output

    # Verify that the item was actually updated in the service
    updated_item = service.get_todo(item.id)
    assert updated_item.description == "New description"


def test_update_command_invalid_id_error():
    """Integration test: Verify that the 'update' command handles invalid IDs."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Try to update an item with an invalid ID
    test_args = ["invalid-id", "New", "description"]

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_update_command(test_args)

    output = captured_output.getvalue()

    # Verify the appropriate error message was shown
    assert "Error: Todo item with ID 'invalid-id' does not exist" in output


def test_delete_command_removes_item():
    """Integration test: Verify that the 'delete' command removes items."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Add an item first
    item = service.add_todo("Item to delete")

    # Verify the item exists before deletion
    all_todos_before = service.get_all_todos()
    assert len(all_todos_before) == 1

    # Simulate deleting the item
    test_args = [item.id]

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_delete_command(test_args)

    output = captured_output.getvalue()

    # Verify the command executed successfully
    assert f"Todo item '{item.id[:8]}' deleted successfully" in output

    # Verify that the item was actually removed from the service
    all_todos_after = service.get_all_todos()
    assert len(all_todos_after) == 0


def test_delete_command_invalid_id_error():
    """Integration test: Verify that the 'delete' command handles invalid IDs."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Try to delete an item with an invalid ID
    test_args = ["invalid-id"]

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_delete_command(test_args)

    output = captured_output.getvalue()

    # Verify the appropriate error message was shown
    assert "Error: Todo item with ID 'invalid-id' does not exist" in output


def test_command_parsing():
    """Integration test: Verify that command parsing works correctly."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Test various command formats
    command, args = ui.parse_command("add Buy groceries")
    assert command == "add"
    assert args == ["Buy", "groceries"]

    command, args = ui.parse_command("view")
    assert command == "view"
    assert args == []

    command, args = ui.parse_command("complete 12345")
    assert command == "complete"
    assert args == ["12345"]

    command, args = ui.parse_command("")
    assert command == ""
    assert args == []


def test_unknown_command_handling():
    """Integration test: Verify that unknown commands are handled gracefully."""
    service = TodoService()
    ui = ConsoleUI(service)

    # Capture printed output
    captured_output = io.StringIO()
    with patch('sys.stdout', new=captured_output):
        ui.handle_command("unknown_command", [])

    output = captured_output.getvalue()

    # Verify the appropriate error message was shown
    assert "Unknown command: unknown_command" in output
    assert "Type 'help' for available commands" in output