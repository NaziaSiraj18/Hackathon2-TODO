"""
Module for handling business logic of the todo application.
"""

from typing import Dict, List, Optional
from src.models import Task

# Global dictionary to store tasks
TASKS: Dict[int, Task] = {}
# Auto-incrementing ID counter
_next_id = 1


def reset_task_system():
    """
    Resets the task system to its initial state.
    This is primarily used for testing purposes to ensure test isolation.
    """
    global TASKS, _next_id
    TASKS = {}
    _next_id = 1


def create_task(title: str, description: str = "") -> Task:
    """
    Creates a new task with the given title and description.

    Args:
        title (str): The title of the task (required, non-empty).
        description (str): The description of the task (optional).

    Returns:
        Task: The newly created task with auto-incremented ID.

    Raises:
        ValueError: If the title is empty.
    """
    global _next_id

    if not title.strip():
        raise ValueError("Title cannot be empty")

    task = Task(id=_next_id, title=title.strip(), description=description.strip(), completed=False)
    TASKS[_next_id] = task
    _next_id += 1

    return task


def get_all_tasks() -> List[Task]:
    """
    Returns all tasks in the system.

    Returns:
        List[Task]: A list of all tasks, sorted by ID.
    """
    return sorted(TASKS.values(), key=lambda task: task.id)


def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
    """
    Updates the title and/or description of an existing task.

    Args:
        task_id (int): The ID of the task to update.
        title (str, optional): The new title for the task.
        description (str, optional): The new description for the task.

    Returns:
        Task: The updated task, or None if the task doesn't exist.
    """
    if task_id not in TASKS:
        return None

    task = TASKS[task_id]

    if title is not None:
        task.title = title.strip()

    if description is not None:
        task.description = description.strip()

    return task


def delete_task(task_id: int) -> bool:
    """
    Deletes a task by its ID.

    Args:
        task_id (int): The ID of the task to delete.

    Returns:
        bool: True if the task was deleted, False if it didn't exist.
    """
    if task_id not in TASKS:
        return False

    del TASKS[task_id]
    return True


def toggle_task_completion(task_id: int) -> Optional[Task]:
    """
    Toggles the completion status of a task.

    Args:
        task_id (int): The ID of the task to toggle.

    Returns:
        Task: The task with updated completion status, or None if the task doesn't exist.
    """
    if task_id not in TASKS:
        return None

    task = TASKS[task_id]
    task.completed = not task.completed

    return task