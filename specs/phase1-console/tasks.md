# Tasks: Phase 1 - Hackathon II: Todo In-Memory Python Console App

## Phase 1: Setup & Core Model

- [ ] Create project structure with required directories and files
  - [ ] Create `constitution.md` in `.specify/memory/`
  - [ ] Create `CLAUDE.md` with instructions for Claude Code
  - [ ] Create `README.md` with project overview
  - [ ] Create `specs/phase1-console/` directory
  - [ ] Create `src/` directory
  - [ ] Create `tests/` directory

- [ ] Implement core data model in `src/models.py`
  - [ ] Define Task class/dataclass with required attributes:
    - [ ] `id`: integer (auto-incrementing)
    - [ ] `title`: string (required, non-empty)
    - [ ] `description`: string (optional, can be empty)
    - [ ] `completed`: boolean (default False)
  - [ ] Add appropriate constructors and methods as needed
  - [ ] Include proper docstrings for all elements

## Phase 2: Business Logic & Testing

- [ ] Write tests for services in `tests/test_services.py` (TDD approach)
  - [ ] Write test for `create_task` function (Add Task user story)
    - [ ] Test creating a task with valid title and description
    - [ ] Test creating a task with empty title (should fail)
    - [ ] Test that new tasks are marked as incomplete by default
    - [ ] Test that IDs are auto-incrementing
  - [ ] Write test for `get_all_tasks` function (View Tasks user story)
    - [ ] Test retrieving an empty task list
    - [ ] Test retrieving a list with multiple tasks
    - [ ] Test that tasks are returned with correct attributes
  - [ ] Write test for `update_task` function (Update Task user story)
    - [ ] Test updating a task's title
    - [ ] Test updating a task's description
    - [ ] Test updating both title and description
    - [ ] Test updating a non-existent task ID (should fail)
  - [ ] Write test for `delete_task` function (Delete Task user story)
    - [ ] Test deleting an existing task
    - [ ] Test deleting a non-existent task ID (should fail)
    - [ ] Test that deleted task is no longer in the list
  - [ ] Write test for `toggle_completion` function (Mark as Complete user story)
    - [ ] Test toggling completion status from False to True
    - [ ] Test toggling completion status from True to False
    - [ ] Test toggling a non-existent task ID (should fail)

- [ ] Implement business logic in `src/services.py`
  - [ ] Implement `create_task` function with validation (Add Task user story)
    - [ ] Validate that title is not empty
    - [ ] Create new task with auto-incrementing ID
    - [ ] Set completion status to False by default
    - [ ] Add task to global dictionary
  - [ ] Implement `get_all_tasks` function (View Tasks user story)
    - [ ] Return all tasks from the global dictionary
    - [ ] Return tasks in a consistent order (by ID)
  - [ ] Implement `update_task` function (Update Task user story)
    - [ ] Validate that task exists
    - [ ] Update title and/or description as provided
    - [ ] Preserve other attributes unchanged
  - [ ] Implement `delete_task` function (Delete Task user story)
    - [ ] Remove task from global dictionary
    - [ ] Return confirmation of deletion
  - [ ] Implement `toggle_completion` function (Mark as Complete user story)
    - [ ] Toggle the completion status of the specified task
    - [ ] Return updated task status

## Phase 3: User Interface

- [ ] Implement menu loop in `src/cli.py`
  - [ ] Create main menu loop that continues until exit option is selected
  - [ ] Display menu options with proper numbering:
    - [ ] 1. Add Task
    - [ ] 2. View Tasks
    - [ ] 3. Update Task
    - [ ] 4. Delete Task
    - [ ] 5. Mark Toggle
    - [ ] 6. Exit
  - [ ] Implement input validation for menu selection

- [ ] Implement UI flows for each user story
  - [ ] Add Task UI flow (Add Task user story)
    - [ ] Prompt user for task title
    - [ ] Validate that title is not empty (re-prompt if empty)
    - [ ] Prompt user for task description (optional)
    - [ ] Call `create_task` service function
    - [ ] Display success or error message
  - [ ] View Tasks UI flow (View Tasks user story)
    - [ ] Call `get_all_tasks` service function
    - [ ] Display tasks with status indicators ([X] for complete, [ ] for incomplete)
    - [ ] Show ID, title, and description for each task
    - [ ] Handle case when no tasks exist
  - [ ] Update Task UI flow (Update Task user story)
    - [ ] Prompt user for task ID
    - [ ] Validate that task exists
    - [ ] Prompt user for new title (optional, keep current if empty)
    - [ ] Prompt user for new description (optional, keep current if empty)
    - [ ] Call `update_task` service function
    - [ ] Display success or error message
  - [ ] Delete Task UI flow (Delete Task user story)
    - [ ] Prompt user for task ID
    - [ ] Validate that task exists
    - [ ] Call `delete_task` service function
    - [ ] Display confirmation or error message
  - [ ] Mark Toggle UI flow (Mark as Complete user story)
    - [ ] Prompt user for task ID
    - [ ] Validate that task exists
    - [ ] Call `toggle_completion` service function
    - [ ] Display new status or error message

- [ ] Implement error handling in UI
  - [ ] Handle invalid menu selections gracefully
  - [ ] Handle non-existent task IDs with appropriate error messages
  - [ ] Handle empty titles with re-prompting
  - [ ] Ensure application doesn't crash on unexpected inputs

## Phase 4: Final Integration

- [ ] Create main entry point in `main.py`
  - [ ] Import necessary functions from `src/cli.py`
  - [ ] Call the main menu loop function
  - [ ] Handle any startup errors gracefully

- [ ] Update README.md with setup instructions
  - [ ] Include instructions for creating virtual environment with UV
  - [ ] Add commands like: `uv venv .venv; source .venv/bin/activate; uv pip install -r requirements.txt if any; python main.py`
  - [ ] Describe how to run the application
  - [ ] Explain the features and usage

- [ ] Demonstrate all features in console
  - [ ] Verify Add Task functionality works as expected
  - [ ] Verify View Tasks functionality works as expected
  - [ ] Verify Update Task functionality works as expected
  - [ ] Verify Delete Task functionality works as expected
  - [ ] Verify Mark as Complete functionality works as expected
  - [ ] Test error handling and edge cases