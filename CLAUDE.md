# CLAUDE.md - Instructions for Claude Code Generation

## Overview
This document provides instructions for Claude Code to generate the Phase 1 Todo In-Memory Python Console App based on the specifications in the project.

## Project Structure
The project should follow this structure:
```
todo-app/
├── constitution.md
├── CLAUDE.md (this file)
├── README.md
├── specs/
│   └── phase1-console/
│       ├── spec.md
│       ├── plan.md
│       ├── adr.md
│       └── tasks.md
├── src/
│   ├── models.py
│   ├── services.py
│   └── cli.py
├── main.py
└── tests/
    └── test_services.py
```

## Code Generation Instructions

### 1. src/models.py
- Create a Task dataclass with the following attributes:
  - `id`: integer (auto-incrementing)
  - `title`: string (required, non-empty)
  - `description`: string (optional, can be empty)
  - `completed`: boolean (default False)
- Include proper docstrings for the class and its attributes

### 2. src/services.py
- Implement a global TASKS dictionary to store tasks
- Implement the following functions:
  - `create_task(title, description)` - creates a new task with auto-incrementing ID
  - `get_all_tasks()` - returns all tasks with status indicators
  - `update_task(task_id, title, description)` - updates task details
  - `delete_task(task_id)` - removes a task by ID
  - `toggle_task_completion(task_id)` - toggles completion status
- Include proper error handling and validation
- Add docstrings for all functions

### 3. src/cli.py
- Implement a continuous menu loop with options:
  1. Add Task
  2. View Tasks
  3. Update Task
  4. Delete Task
  5. Mark Toggle
  6. Exit
- Implement user input handling for each option
- Call appropriate service functions
- Display appropriate error messages like "Invalid ID"
- Ensure user-friendly error handling

### 4. main.py
- Create entry point with `if __name__ == "__main__":` guard
- Run the CLI menu loop

### 5. tests/test_services.py (optional)
- Write pytest tests for all service functions
- Test both success and failure cases
- Include edge cases and error conditions

## Coding Standards
- Follow PEP 8 guidelines
- Include comprehensive docstrings
- Implement clean, modular code
- Use proper error handling with user-friendly messages
- No external dependencies beyond Python standard library
- Use Python 3.13+ features where appropriate