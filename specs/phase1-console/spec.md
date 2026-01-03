# Specification: Phase 1 - Hackathon II: Todo In-Memory Python Console App

## 1. Overview

This specification outlines the development of a command-line todo application as part of Hackathon II. The application will store tasks in memory using Python, developed with Claude Code and Spec-Kit Plus following spec-driven development practices.

This is the foundational phase of the project, focusing on implementing core functionality with a simple in-memory storage system. The application will provide users with the ability to manage their tasks through a console interface, without requiring any persistent storage or external dependencies beyond Python's standard library.

The project will strictly follow spec-driven development methodology as outlined in the hackathon requirements, where detailed specifications guide the implementation process. Specifications will be refined iteratively until Claude Code can generate the correct implementation without manual intervention. This approach ensures that the implementation aligns perfectly with the specified requirements.

## 2. User Stories

### Add Task
As a user, I want to add tasks with a title and description so that I can keep track of what I need to do.
- Given I am using the todo app
- When I choose to add a new task
- Then I should be prompted to enter a title and description
- And the task should be added to my list with a unique ID
- And the task should be marked as incomplete by default

### View Tasks
As a user, I want to view all my tasks with status indicators so that I can see what I need to do and what I've completed.
- Given I have tasks in my list
- When I choose to view my tasks
- Then I should see a list of all tasks with their IDs, titles, descriptions, and completion status
- And incomplete tasks should be clearly marked differently from completed tasks

### Update Task
As a user, I want to modify the details of a task so that I can keep my task information up-to-date.
- Given I have tasks in my list
- When I choose to update a task
- Then I should be prompted to enter the task ID
- And I should be able to modify the title and/or description
- And the task details should be updated in the list

### Delete Task
As a user, I want to remove tasks by ID so that I can clean up tasks I no longer need.
- Given I have tasks in my list
- When I choose to delete a task
- Then I should be prompted to enter the task ID
- And the task with that ID should be removed from the list
- And I should receive confirmation that the task was deleted

### Mark as Complete
As a user, I want to toggle the completion status of tasks so that I can track what I've finished.
- Given I have tasks in my list
- When I choose to mark a task as complete/incomplete
- Then I should be prompted to enter the task ID
- And the completion status of the task should be toggled
- And I should receive confirmation of the status change

## 3. Technical Implementation

### Storage
- Tasks will be stored in a global Python dictionary in memory
- Each task will be stored with a unique auto-incrementing integer ID as the key
- The value will be a dictionary containing the task details (title, description, completion status)

### Menu System
- The application will present a continuous loop menu until the user chooses to exit
- The menu will provide options for all core functionality (add, view, update, delete, mark complete, exit)
- The menu will be displayed after each operation until the user selects the exit option

### ID Management
- Task IDs will be auto-incrementing unique integers
- The ID counter will start at 1 and increment with each new task
- Deleted task IDs will not be reused to prevent confusion

### Language and Dependencies
- The application will be written in Python 3.13+
- UV will be used for project management
- Only Python standard library components will be used (no external dependencies)
- Code will follow PEP 8 standards with clean, modular structure

### Code Quality
- All functions and modules will include comprehensive docstrings
- Proper error handling will be implemented with user-friendly error messages
- Input validation will be performed to ensure data integrity
- The code will be organized in a modular fashion with clear separation of concerns

## Clarifications and Edge Cases

### Task Structure
- Each task will be represented as a dictionary with the following structure:
  - id: integer (auto-incrementing, starting from 1)
  - title: string (required, non-empty)
  - description: string (optional, can be empty)
  - completed: boolean (default False for new tasks)

### Menu Options
- The main menu will provide the following numbered options:
  1. Add Task - Add a new task with title and description
  2. View Tasks - Display all tasks with status indicators ([X] for complete, [ ] for incomplete)
  3. Update Task - Modify the title or description of an existing task
  4. Delete Task - Remove a task by its ID
  5. Mark Toggle - Toggle the completion status of a task
  6. Exit - Quit the application

### Edge Cases and Error Handling
- Invalid inputs (e.g., empty title) should prompt the user for re-entry
- When a non-existent ID is provided, the application should display an error like "Task ID not found"
- The application should handle invalid menu selections gracefully with appropriate error messages
- Input validation should ensure that titles are not empty when adding or updating tasks
- The application should handle unexpected inputs gracefully without crashing

### Compliance Requirements
- The application must use in-memory storage only, with no persistence to files or databases
- No external dependencies beyond Python's standard library should be used
- The code should follow modular design principles with clean separation of concerns
- All functions should be well-documented with docstrings

### Additional Deliverables Notes
- README.md should include setup instructions such as:
  - Creating a virtual environment with `uv venv`
  - Activating the environment
  - Running the application with `python main.py`
- CLAUDE.md should include instructions for code generation using Claude, including:
  - How to use the specifications to generate code
  - Best practices for refining specs until Claude Code generates correct implementations
  - Troubleshooting common issues in the spec-to-code process