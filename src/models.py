"""
Module for defining the Task dataclass.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a task in the todo application.
    
    Attributes:
        id (int): The unique identifier for the task (auto-incrementing).
        title (str): The title of the task (required, non-empty).
        description (str): The description of the task (optional, can be empty).
        completed (bool): The completion status of the task (default False).
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False