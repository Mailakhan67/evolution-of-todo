"""Main CLI application loop for the Todo Console App."""

import os
from typing import Optional
from .commands import (
    add_task, view_tasks, delete_task, update_task, 
    mark_complete, show_help
)


def clear_screen():
    """Clear the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def get_user_input(prompt: str) -> str:
    """Get input from user with a prompt."""
    return input(prompt).strip()


def display_menu():
    """Display the main menu."""
    print("\nTodo Console App")
    print("----------------")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Update Task")
    print("5. Mark as Complete")
    print("6. Help")
    print("0. Exit")
    print()


def handle_add_task():
    """Handle the Add Task functionality."""
    print("\n--- Add Task ---")
    title = get_user_input("Enter task title: ")
    
    if not title:
        print("Task title cannot be empty!")
        return
    
    description = get_user_input("Enter task description (optional, press Enter to skip): ")
    description = description if description else None
    
    task = add_task(title, description)
    print(f"Task '{task.title}' added successfully with ID {task.id}")


def handle_view_tasks():
    """Handle the View Tasks functionality."""
    print("\n--- View Tasks ---")
    view_tasks()


def handle_delete_task():
    """Handle the Delete Task functionality."""
    print("\n--- Delete Task ---")
    try:
        task_id = int(get_user_input("Enter task ID to delete: "))
        success = delete_task(task_id)
        
        if success:
            print(f"Task with ID {task_id} deleted successfully")
        else:
            print(f"No task found with ID {task_id}")
    except ValueError:
        print("Invalid input. Please enter a valid task ID (number).")


def handle_update_task():
    """Handle the Update Task functionality."""
    print("\n--- Update Task ---")
    try:
        task_id = int(get_user_input("Enter task ID to update: "))
        
        # Check if task exists
        from .storage import get_task_by_id
        task = get_task_by_id(task_id)
        if not task:
            print(f"No task found with ID {task_id}")
            return
        
        print(f"Current task: {task.title}")
        if task.description:
            print(f"Current description: {task.description}")
        
        new_title = get_user_input("Enter new title (press Enter to keep current): ")
        new_title = new_title if new_title else None
        
        new_description = get_user_input("Enter new description (press Enter to keep current): ")
        new_description = new_description if new_description else None
        
        success = update_task(task_id, new_title, new_description)
        
        if success:
            print(f"Task with ID {task_id} updated successfully")
        else:
            print(f"Failed to update task with ID {task_id}")
    except ValueError:
        print("Invalid input. Please enter a valid task ID (number).")


def handle_mark_complete():
    """Handle the Mark as Complete functionality."""
    print("\n--- Mark as Complete ---")
    try:
        task_id = int(get_user_input("Enter task ID to mark as complete: "))
        success = mark_complete(task_id, True)
        
        if success:
            print(f"Task with ID {task_id} marked as complete")
        else:
            print(f"No task found with ID {task_id}")
    except ValueError:
        print("Invalid input. Please enter a valid task ID (number).")


def handle_choice(choice: str):
    """Handle the user's menu choice."""
    choice_lower = choice.lower().strip()
    
    # Map short commands to numbers
    if choice_lower in ['a', 'add']:
        choice_num = '1'
    elif choice_lower in ['v', 'view', 'list']:
        choice_num = '2'
    elif choice_lower in ['d', 'delete']:
        choice_num = '3'
    elif choice_lower in ['u', 'update']:
        choice_num = '4'
    elif choice_lower in ['c', 'complete', 'done']:
        choice_num = '5'
    elif choice_lower in ['h', 'help']:
        choice_num = '6'
    elif choice_lower in ['q', 'quit', 'exit']:
        choice_num = '0'
    else:
        choice_num = choice_lower
    
    if choice_num == '1':
        handle_add_task()
    elif choice_num == '2':
        handle_view_tasks()
    elif choice_num == '3':
        handle_delete_task()
    elif choice_num == '4':
        handle_update_task()
    elif choice_num == '5':
        handle_mark_complete()
    elif choice_num == '6':
        show_help()
    elif choice_num == '0':
        return False  # Signal to exit
    else:
        print(f"Invalid choice: '{choice}'. Please enter a valid option.")
    
    return True  # Continue running


def main():
    """Main application loop."""
    print("Welcome to the Todo Console App!")
    
    while True:
        clear_screen()
        display_menu()
        
        user_choice = get_user_input("Enter your choice: ")
        
        should_continue = handle_choice(user_choice)
        
        if not should_continue:
            break
        
        # Pause to let user see the result before showing menu again
        input("\nPress Enter to continue...")
    
    print("\nGoodbye!")


if __name__ == "__main__":
    main()