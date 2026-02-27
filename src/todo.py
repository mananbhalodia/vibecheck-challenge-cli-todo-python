#!/usr/bin/env python3
"""CLI Todo Application.

Usage:
    python src/todo.py add <description>
    python src/todo.py list
    python src/todo.py complete <id>
    python src/todo.py delete <id>
    python src/todo.py clear
"""

import json
import sys
from pathlib import Path

TODO_FILE = Path("todos.json")


def load_todos() -> dict:
    """Load todos from the JSON file. Returns dict with 'next_id' and 'todos' list."""
    # TODO: Implement — read and parse TODO_FILE, return default structure if file doesn't exist
    pass


def save_todos(data: dict) -> None:
    """Save todos dict to the JSON file."""
    # TODO: Implement — write data as JSON to TODO_FILE
    pass


def add_todo(description: str) -> None:
    """Add a new todo with the given description. Print the new todo's ID."""
    # TODO: Implement — create todo with auto-incrementing ID, save, and print ID
    pass


def list_todos() -> None:
    """List all todos in the format: [ID] [✓/✗] description"""
    # TODO: Implement — load todos and print each one
    pass


def complete_todo(todo_id: int) -> None:
    """Mark a todo as completed. Print error to stderr if ID not found."""
    # TODO: Implement — find todo by ID, mark completed, save
    pass


def delete_todo(todo_id: int) -> None:
    """Delete a todo by ID. Print error to stderr if ID not found."""
    # TODO: Implement — find and remove todo by ID, save
    pass


def clear_completed() -> None:
    """Remove all completed todos."""
    # TODO: Implement — filter out completed todos, save
    pass


def main():
    """Parse command-line arguments and dispatch to the appropriate function."""
    # TODO: Implement — parse sys.argv, call the right function, handle errors
    pass


if __name__ == "__main__":
    main()
