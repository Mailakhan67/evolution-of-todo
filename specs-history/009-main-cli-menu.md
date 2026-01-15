# Specification: Main CLI Menu & Application Loop

## 1. Feature Overview
Implements the main application loop with a clean numbered menu interface that allows users to navigate and execute all available functionality.

## 2. User Stories & Acceptance Criteria
- As a user, I want to see a clear menu with numbered options so I can easily navigate the application
- As a user, I want to be able to select options by number or short commands for convenience
- As a user, I want clear feedback when I enter an invalid option so I can correct my input without the app crashing
- As a user, I want the console to be cleared before showing the menu for a clean interface
- As a user, I want the app to exit cleanly when I choose to quit

## 3. Functional Requirements
- FR-001: System MUST display the exact menu text: "Todo Console App\n----------------\n1. Add Task\n2. View Tasks\n3. Delete Task\n4. Update Task\n5. Mark as Complete\n6. Help\n0. Exit\nEnter your choice:"
- FR-002: System MUST accept numeric input (0-6) and execute corresponding functionality
- FR-003: System MUST accept short command aliases: 'a'/'add' → 1, 'v'/'view'/'list' → 2, 'd'/'delete' → 3, 'u'/'update' → 4, 'c'/'complete'/'done' → 5, 'h'/'help' → 6, 'q'/'quit'/'exit' → 0
- FR-004: System MUST handle input case-insensitively (e.g., 'A', 'ADD', 'a' all work the same)
- FR-005: System MUST clear the screen before displaying the menu using os.system('cls' if os.name == 'nt' else 'clear')
- FR-006: System MUST pause after each command execution with "Press Enter to continue..." message
- FR-007: System MUST show error message for invalid input and continue the loop
- FR-008: System MUST print "Goodbye!" and exit cleanly when exit option is selected
- FR-009: System MUST run in an infinite loop until user chooses to exit
- FR-010: System MUST handle numeric input errors gracefully (non-numeric input for tasks requiring IDs)

## 4. Non-Functional Requirements
- Clean console UX with proper screen clearing
- No infinite loops on error
- Simple, readable code structure
- Responsive user interface with immediate feedback

## 5. Technical Design
- File: src/todo_app/main.py
- Main function structure: while True loop with menu display, input handling, and command execution
- Use match-case (Python 3.10+) for command handling
- Import required modules: os, typing if needed
- All core logic in main.py (or app.py)

## 6. Implementation Tasks
1. Import required modules (os, typing if needed)
2. Define clear_screen() function to clear console
3. Define display_menu() function to show menu options
4. Define handle_choice() function to process user input and execute commands
5. Define main() function with while True loop
6. Handle all 6 commands + help + exit + invalid input
7. Add pause after each command execution
8. Implement proper error handling for invalid numeric inputs

## 7. Test Cases (manual console tests)
- Enter 1 → should call add_task
- Enter 'v' → should show view_tasks
- Enter 999 → invalid choice message
- Enter 0 → exit message and stop
- Enter non-numeric input → error handling
- Enter 'q' → exit command

## 8. Integration Notes
- Assumes prior specs for Task model and all command functions are implemented
- This spec ties everything together into a cohesive application
- Depends on all previously implemented command functions