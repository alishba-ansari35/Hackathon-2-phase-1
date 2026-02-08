"""
Console UI for the todo application.

Provides the command-line interface for users to interact with the todo list.
Handles command parsing, user input, and output formatting.
"""
from typing import Optional
import sys
from ..services.todo_service import TodoService


class ConsoleUI:
    """
    Console-based user interface for the todo application.

    Handles user input/output and dispatches commands to the TodoService.
    """

    def __init__(self, todo_service: TodoService):
        """
        Initialize the ConsoleUI with a TodoService instance.

        Args:
            todo_service (TodoService): The service to handle todo operations
        """
        self.todo_service = todo_service
        self.running = True

    def display_help(self):
        """Display help information for available commands."""
        help_text = """
Available commands:
  add <description>     - Add a new todo item
  view                  - View all todo items
  complete <id>         - Mark a todo item as complete
  update <id> <desc>    - Update a todo item description
  delete <id>           - Delete a todo item
  help                  - Show this help message
  quit/exit             - Exit the application
        """
        print(help_text)

    def display_welcome(self):
        """Display welcome message to the user."""
        print("Welcome to the Console Todo Application!")
        print("Type 'help' for available commands or 'quit' to exit.\n")

    def display_todo_list(self):
        """Display all todo items in a formatted way."""
        all_todos = self.todo_service.get_all_todos()

        if not all_todos:
            print("No todo items in the list.")
            return

        print("\nYour Todo List:")
        print("-" * 50)

        for todo in all_todos:
            status = "[x]" if todo.completed else "[ ]"
            print(f"{todo.id[:8]} {status} {todo.description}")
        print("-" * 50)
        print(f"Total: {len(all_todos)} items\n")

    def parse_command(self, user_input: str) -> tuple:
        """
        Parse the user input into command and arguments.

        Args:
            user_input (str): Raw user input string

        Returns:
            tuple: (command, arguments) where command is the action and arguments is a list of parameters
        """
        parts = user_input.strip().split()
        if not parts:
            return "", []

        command = parts[0].lower()
        arguments = parts[1:]

        return command, arguments

    def handle_add_command(self, args: list):
        """Handle the 'add' command to add a new todo item."""
        if len(args) == 0:
            print("Error: Please provide a description for the todo item.")
            print("Usage: add <description>")
            return

        description = " ".join(args)

        try:
            new_todo = self.todo_service.add_todo(description)
            print(f"Todo item added with ID: {new_todo.id[:8]}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_command(self, args: list):
        """Handle the 'view' command to display all todo items."""
        if args:
            print("Error: View command doesn't take any arguments.")
            print("Usage: view")
            return

        self.display_todo_list()

    def handle_complete_command(self, args: list):
        """Handle the 'complete' command to mark a todo item as complete."""
        if len(args) != 1:
            print("Error: Please provide the ID of the todo item to complete.")
            print("Usage: complete <id>")
            return

        todo_id = args[0]

        try:
            todo = self.todo_service.mark_todo_completed(todo_id)
            print(f"Todo item '{todo.id[:8]}' marked as complete")
        except KeyError:
            print(f"Error: Todo item with ID '{todo_id}' does not exist")
        except Exception as e:
            print(f"Error: {e}")

    def handle_update_command(self, args: list):
        """Handle the 'update' command to update a todo item's description."""
        if len(args) < 2:
            print("Error: Please provide both ID and new description.")
            print("Usage: update <id> <new_description>")
            return

        todo_id = args[0]
        new_description = " ".join(args[1:])

        try:
            updated_todo = self.todo_service.update_todo(todo_id, new_description)
            print(f"Todo item '{updated_todo.id[:8]}' updated successfully")
        except KeyError:
            print(f"Error: Todo item with ID '{todo_id}' does not exist")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete_command(self, args: list):
        """Handle the 'delete' command to remove a todo item."""
        if len(args) != 1:
            print("Error: Please provide the ID of the todo item to delete.")
            print("Usage: delete <id>")
            return

        todo_id = args[0]

        try:
            result = self.todo_service.delete_todo(todo_id)
            if result:
                print(f"Todo item '{todo_id[:8]}' deleted successfully")
            else:
                print(f"Error: Todo item with ID '{todo_id}' does not exist")
        except Exception as e:
            print(f"Error: {e}")

    def handle_quit_command(self, args: list):
        """Handle the 'quit' or 'exit' command to stop the application."""
        self.running = False
        print("Goodbye!")

    def handle_help_command(self, args: list):
        """Handle the 'help' command to display help information."""
        self.display_help()

    def handle_command(self, command: str, args: list):
        """
        Dispatch the command to the appropriate handler.

        Args:
            command (str): The command to execute
            args (list): Arguments for the command
        """
        handlers = {
            'add': self.handle_add_command,
            'view': self.handle_view_command,
            'complete': self.handle_complete_command,
            'update': self.handle_update_command,
            'delete': self.handle_delete_command,
            'quit': self.handle_quit_command,
            'exit': self.handle_quit_command,
            'help': self.handle_help_command,
        }

        if command in handlers:
            handlers[command](args)
        else:
            print(f"Unknown command: {command}. Type 'help' for available commands.")

    def run(self):
        """Start the main application loop."""
        self.display_welcome()

        while self.running:
            try:
                user_input = input("> ").strip()

                if not user_input:
                    continue

                command, args = self.parse_command(user_input)
                self.handle_command(command, args)

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break