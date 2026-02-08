#!/usr/bin/env python3
"""
Main entry point for the Console Todo Application.

This module initializes the application components and starts the console UI.
"""
from .services.todo_service import TodoService
from .cli.console_ui import ConsoleUI


def main():
    """Initialize and run the console todo application."""
    # Initialize the TodoService
    todo_service = TodoService()

    # Initialize the ConsoleUI with the TodoService
    console_ui = ConsoleUI(todo_service)

    # Start the application
    console_ui.run()


if __name__ == "__main__":
    main()