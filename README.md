# Todo Console App - Phase I

This is the Phase I implementation of the "Evolution of Todo" project - a console-based todo application with in-memory storage.

## Features

- Add, view, delete, update, and mark tasks as complete
- Clean menu interface with numeric and short command options
- In-memory storage (no persistence)
- Error handling and user-friendly prompts

## Requirements

- Python 3.13+
- UV package manager

## Installation

1. Clone the repository
2. Install dependencies with UV:
   ```
   uv sync
   ```

## Usage

Run the application:
```
python -m src.todo_app.main
```

Or if you've installed it as a package:
```
python -c "from src.todo_app.main import main; main()"
```

## Commands

The application provides both numeric and short command options:

- `1` or `a`/`add` - Add a new task
- `2` or `v`/`view`/`list` - View all tasks
- `3` or `d`/`delete` - Delete a task by ID
- `4` or `u`/`update` - Update a task by ID
- `5` or `c`/`complete`/`done` - Mark a task as complete
- `6` or `h`/`help` - Show help information
- `0` or `q`/`quit`/`exit` - Exit the application

## Project Structure

- `src/todo_app/models.py` - Task data model
- `src/todo_app/storage.py` - In-memory storage implementation
- `src/todo_app/commands.py` - All command functions
- `src/todo_app/main.py` - Main application loop with menu interface

## Development

This project follows a spec-driven development approach where every piece of functionality comes from a separate specification file. All code was generated from specifications with no manual coding.