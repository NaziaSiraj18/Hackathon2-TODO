"""
Module for handling the command-line interface of the todo application.
"""

from typing import Optional
from src.services import (
    create_task,
    get_all_tasks,
    update_task,
    delete_task,
    toggle_task_completion
)


def display_menu():
    """Displays the main menu options."""
    print("\n--- Todo App Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Toggle")
    print("6. Exit")
    print("---------------------")


def get_user_choice() -> int:
    """
    Prompts the user for a menu choice and validates the input.
    
    Returns:
        int: The user's menu choice (1-6).
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def add_task_ui():
    """Handles the UI flow for adding a new task."""
    print("\n--- Add New Task ---")
    
    while True:
        title = input("Enter task title: ").strip()
        if title:
            break
        print("Title cannot be empty. Please try again.")
    
    description = input("Enter task description (optional): ").strip()
    
    try:
        task = create_task(title, description)
        print(f"Task '{task.title}' added successfully with ID {task.id}!")
    except ValueError as e:
        print(f"Error: {e}")


def view_tasks_ui():
    """Handles the UI flow for viewing all tasks."""
    print("\n--- All Tasks ---")
    tasks = get_all_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        print(f"{status} ID: {task.id} | Title: {task.title} | Description: {task.description}")


def update_task_ui():
    """Handles the UI flow for updating a task."""
    print("\n--- Update Task ---")
    
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    # Check if task exists
    current_task = None
    for task in get_all_tasks():
        if task.id == task_id:
            current_task = task
            break
    
    if not current_task:
        print(f"Error: Task ID {task_id} not found")
        return
    
    print(f"Current title: {current_task.title}")
    new_title = input("Enter new title (press Enter to keep current): ").strip()
    new_title = new_title if new_title else None
    
    print(f"Current description: {current_task.description}")
    new_description = input("Enter new description (press Enter to keep current): ").strip()
    new_description = new_description if new_description else None
    
    updated_task = update_task(task_id, new_title, new_description)
    
    if updated_task:
        print(f"Task ID {task_id} updated successfully!")
    else:
        print(f"Error: Could not update task ID {task_id}")


def delete_task_ui():
    """Handles the UI flow for deleting a task."""
    print("\n--- Delete Task ---")
    
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    if delete_task(task_id):
        print(f"Task ID {task_id} deleted successfully!")
    else:
        print(f"Error: Task ID {task_id} not found")


def toggle_task_ui():
    """Handles the UI flow for toggling task completion status."""
    print("\n--- Toggle Task Completion ---")
    
    try:
        task_id = int(input("Enter task ID to toggle: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    task = toggle_task_completion(task_id)
    
    if task:
        status = "completed" if task.completed else "incomplete"
        print(f"Task ID {task_id} is now {status}!")
    else:
        print(f"Error: Task ID {task_id} not found")


def run_cli():
    """Runs the main CLI loop."""
    print("Welcome to the Todo App!")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            add_task_ui()
        elif choice == 2:
            view_tasks_ui()
        elif choice == 3:
            update_task_ui()
        elif choice == 4:
            delete_task_ui()
        elif choice == 5:
            toggle_task_ui()
        elif choice == 6:
            print("Thank you for using the Todo App. Goodbye!")
            break
        
        # Pause to let user see the result before showing the menu again
        input("\nPress Enter to continue...")