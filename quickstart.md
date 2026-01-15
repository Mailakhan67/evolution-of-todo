# Quickstart Guide: Todo Console App

This guide will walk you through using the Todo Console App for Phase I of the "Evolution of Todo" project.

## Running the Application

To run the application, use the following command from the project root:

```
python -m src.todo_app.main
```

## Using the Application

Once you start the application, you'll see a menu with the following options:

```
Todo Console App
----------------
1. Add Task
2. View Tasks
3. Delete Task
4. Update Task
5. Mark as Complete
6. Help
0. Exit
```

### Adding a Task

Select option `1` or type `a`/`add` to add a new task. You'll be prompted to enter:

1. Task title (required)
2. Task description (optional)

### Viewing Tasks

Select option `2` or type `v`/`view`/`list` to see all your tasks. Each task will be displayed with:

- Status indicator (O for pending, X for completed)
- Task ID
- Title
- Status
- Description (if available)

### Deleting a Task

Select option `3` or type `d`/`delete` to remove a task. You'll need to enter the task ID.

### Updating a Task

Select option `4` or type `u`/`update` to modify a task. You'll need to enter:

1. The task ID
2. New title (or press Enter to keep the current title)
3. New description (or press Enter to keep the current description)

### Marking a Task as Complete

Select option `5` or type `c`/`complete`/`done` to toggle a task's completion status. You'll need to enter the task ID.

### Getting Help

Select option `6` or type `h`/`help` to see detailed information about all available commands.

### Exiting the Application

Select option `0` or type `q`/`quit`/`exit` to close the application.

## Example Usage Session

Here's an example of how you might use the application:

1. Start the application
2. Choose option `1` to add a task titled "Buy groceries"
3. Choose option `2` to view your task
4. Choose option `5` to mark the task as complete
5. Choose option `2` again to see the updated status
6. Choose option `0` to exit

## Features

- Clean, easy-to-use menu interface
- Support for both numeric and short command inputs
- In-memory storage for tasks during the session
- Clear visual indicators for task status
- Error handling for invalid inputs
- Help system for guidance