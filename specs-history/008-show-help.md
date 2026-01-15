# Specification: Show Help

## 1. Feature Overview
Implements functionality to display help information with available commands and usage instructions.

## 2. User Stories & Acceptance Criteria
- As a user, I want to see help information about available commands
- As a system, I need to provide clear instructions on how to use the application
- As a developer, I need a function that prints help information to the console

## 3. Functional Requirements
- FR-001: System MUST provide a show_help function
- FR-002: show_help function MUST print detailed help information about all available commands
- FR-003: Help information MUST include both numeric and short command options
- FR-004: Help information MUST be formatted in a clear, readable way
- FR-005: Help information MUST include descriptions of what each command does

## 4. Non-Functional Requirements
- Clear, well-formatted output
- Comprehensive information about all commands
- Easy to read and understand

## 5. Technical Design
- File: src/todo_app/commands.py
- Function: show_help() -> None
- Implementation: Print formatted help text with all commands and their descriptions

## 6. Implementation Tasks
1. Define show_help function with no parameters
2. Create formatted help text with all numeric commands and descriptions
3. Create formatted help text with all short commands and their corresponding actions
4. Print the help information to the console

## 7. Test Cases (manual console tests)
- Call show_help function and verify all commands are displayed
- Verify formatting is clear and readable
- Verify both numeric and short commands are included
- Verify descriptions are accurate

## 8. Integration Notes
- Called from main menu when user selects "Help"
- Provides essential information for user navigation