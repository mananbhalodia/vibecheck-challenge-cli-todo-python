# CLI Todo App

Build a command-line todo application in Python.

## Requirements

Your application must support the following commands via `python src/todo.py <command> [args]`:

### Commands

- **`add <description>`** — Add a new todo item. Prints the new todo's ID.
- **`list`** — List all todos, showing ID, status (done/pending), and description.
- **`complete <id>`** — Mark a todo as completed by its ID.
- **`delete <id>`** — Delete a todo by its ID.
- **`clear`** — Delete all completed todos.

### Behavior

- Todos are persisted to a `todos.json` file in the current working directory.
- Each todo has a unique numeric ID (auto-incrementing, starting at 1).
- IDs are never reused — if you add 3 todos and delete #2, the next todo is #4.
- `list` output format: one line per todo — `[ID] [✓/✗] description`
  - `✓` for completed, `✗` for pending
- If a command references a non-existent ID, print `Error: Todo <id> not found` to stderr and exit with code 1.
- If no command or an unknown command is given, print a usage message to stderr and exit with code 1.
- The program exits with code 0 on success.

## Getting Started

1. Look at `src/todo.py` — it has the skeleton structure with `TODO` comments.
2. Implement each function to pass the test suite.
3. Run tests with `pytest tests/ -v`.

## Constraints

- Python 3.12+ (no external dependencies required beyond pytest for testing)
- Only use the standard library (`json`, `sys`, `os`, `pathlib`)
