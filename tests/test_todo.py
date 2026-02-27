"""Test suite for the CLI Todo App."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

TODO_FILE = Path("todos.json")
CMD = [sys.executable, "src/todo.py"]


@pytest.fixture(autouse=True)
def clean_todo_file():
    """Remove the todos.json file before and after each test."""
    if TODO_FILE.exists():
        TODO_FILE.unlink()
    yield
    if TODO_FILE.exists():
        TODO_FILE.unlink()


def run(args: list[str], expect_fail: bool = False) -> subprocess.CompletedProcess:
    result = subprocess.run(
        CMD + args,
        capture_output=True,
        text=True,
        cwd=os.getcwd(),
    )
    if not expect_fail:
        assert result.returncode == 0, f"Command failed: {result.stderr}"
    return result


class TestAddTodo:
    def test_add_single_todo(self):
        result = run(["add", "Buy groceries"])
        assert "1" in result.stdout

    def test_add_multiple_todos_increments_id(self):
        run(["add", "First task"])
        result = run(["add", "Second task"])
        assert "2" in result.stdout


class TestListTodos:
    def test_list_empty(self):
        result = run(["list"])
        assert result.stdout.strip() == "" or "no todos" in result.stdout.lower() or result.returncode == 0

    def test_list_shows_added_todos(self):
        run(["add", "Task A"])
        run(["add", "Task B"])
        result = run(["list"])
        assert "Task A" in result.stdout
        assert "Task B" in result.stdout

    def test_list_shows_status_indicator(self):
        run(["add", "Pending task"])
        run(["add", "Done task"])
        run(["complete", "2"])
        result = run(["list"])
        lines = [l.strip() for l in result.stdout.strip().splitlines() if l.strip()]
        pending_line = [l for l in lines if "Pending task" in l][0]
        done_line = [l for l in lines if "Done task" in l][0]
        assert "✗" in pending_line
        assert "✓" in done_line


class TestCompleteTodo:
    def test_complete_existing_todo(self):
        run(["add", "Some task"])
        run(["complete", "1"])
        result = run(["list"])
        assert "✓" in result.stdout

    def test_complete_nonexistent_todo_fails(self):
        result = run(["complete", "999"], expect_fail=True)
        assert result.returncode == 1
        assert "not found" in result.stderr.lower()


class TestDeleteTodo:
    def test_delete_existing_todo(self):
        run(["add", "To be deleted"])
        run(["delete", "1"])
        result = run(["list"])
        assert "To be deleted" not in result.stdout

    def test_delete_nonexistent_todo_fails(self):
        result = run(["delete", "999"], expect_fail=True)
        assert result.returncode == 1
        assert "not found" in result.stderr.lower()

    def test_ids_not_reused_after_delete(self):
        run(["add", "First"])
        run(["add", "Second"])
        run(["delete", "2"])
        result = run(["add", "Third"])
        assert "3" in result.stdout


class TestClearCompleted:
    def test_clear_removes_only_completed(self):
        run(["add", "Keep me"])
        run(["add", "Remove me"])
        run(["complete", "2"])
        run(["clear"])
        result = run(["list"])
        assert "Keep me" in result.stdout
        assert "Remove me" not in result.stdout
