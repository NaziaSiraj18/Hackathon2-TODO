"""
Unit tests for the services module using pytest.
"""

import pytest
from src.services import create_task, get_all_tasks, update_task, delete_task, toggle_task_completion, reset_task_system


class TestCreateTask:
    def setup_method(self):
        """Reset the task system before each test."""
        reset_task_system()

    def test_create_task_with_valid_data(self):
        """Test creating a task with valid title and description."""
        task = create_task("Test Title", "Test Description")
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_create_task_with_empty_title_raises_error(self):
        """Test that creating a task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            create_task("", "Test Description")

    def test_create_task_with_whitespace_only_title_raises_error(self):
        """Test that creating a task with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            create_task("   ", "Test Description")

    def test_create_task_auto_increment_id(self):
        """Test that task IDs are auto-incrementing."""
        task1 = create_task("First Task")
        task2 = create_task("Second Task")
        assert task1.id == 1
        assert task2.id == 2


class TestGetAllTasks:
    def setup_method(self):
        """Reset the task system before each test."""
        reset_task_system()

    def test_get_all_tasks_empty_initially(self):
        """Test that initially there are no tasks."""
        tasks = get_all_tasks()
        assert len(tasks) == 0

    def test_get_all_tasks_returns_all_tasks(self):
        """Test that get_all_tasks returns all created tasks."""
        create_task("Task 1")
        create_task("Task 2")
        create_task("Task 3")

        tasks = get_all_tasks()
        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3

    def test_get_all_tasks_returns_sorted_by_id(self):
        """Test that tasks are returned in order of ID."""
        create_task("Task 3")
        create_task("Task 1")
        create_task("Task 2")

        tasks = get_all_tasks()
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3


class TestUpdateTask:
    def setup_method(self):
        """Reset the task system before each test."""
        reset_task_system()

    def test_update_task_title_and_description(self):
        """Test updating both title and description of a task."""
        task = create_task("Original Title", "Original Description")

        updated_task = update_task(task.id, "New Title", "New Description")

        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed is False

    def test_update_task_only_title(self):
        """Test updating only the title of a task."""
        task = create_task("Original Title", "Original Description")

        updated_task = update_task(task.id, title="New Title")

        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"

    def test_update_task_only_description(self):
        """Test updating only the description of a task."""
        task = create_task("Original Title", "Original Description")

        updated_task = update_task(task.id, description="New Description")

        assert updated_task is not None
        assert updated_task.title == "Original Title"
        assert updated_task.description == "New Description"

    def test_update_nonexistent_task_returns_none(self):
        """Test that updating a non-existent task returns None."""
        result = update_task(999, "New Title")
        assert result is None


class TestDeleteTask:
    def setup_method(self):
        """Reset the task system before each test."""
        reset_task_system()

    def test_delete_existing_task(self):
        """Test deleting an existing task."""
        task = create_task("Test Task")
        initial_tasks = get_all_tasks()
        assert len(initial_tasks) == 1

        result = delete_task(task.id)

        assert result is True
        final_tasks = get_all_tasks()
        assert len(final_tasks) == 0

    def test_delete_nonexistent_task(self):
        """Test that deleting a non-existent task returns False."""
        result = delete_task(999)
        assert result is False


class TestToggleTaskCompletion:
    def setup_method(self):
        """Reset the task system before each test."""
        reset_task_system()

    def test_toggle_completion_from_false_to_true(self):
        """Test toggling completion status from False to True."""
        task = create_task("Test Task")
        assert task.completed is False

        toggled_task = toggle_task_completion(task.id)

        assert toggled_task is not None
        assert toggled_task.completed is True

    def test_toggle_completion_from_true_to_false(self):
        """Test toggling completion status from True to False."""
        task = create_task("Test Task")
        # Manually set to True first
        task.completed = True
        assert task.completed is True

        toggled_task = toggle_task_completion(task.id)

        assert toggled_task is not None
        assert toggled_task.completed is False

    def test_toggle_nonexistent_task_returns_none(self):
        """Test that toggling a non-existent task returns None."""
        result = toggle_task_completion(999)
        assert result is None