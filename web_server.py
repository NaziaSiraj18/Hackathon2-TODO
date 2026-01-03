"""
Web server implementation of the Todo application using Flask.
Allows the application to be accessed via localhost.
"""

from flask import Flask, request, jsonify, render_template_string
from src.services import (
    create_task,
    get_all_tasks,
    update_task,
    delete_task,
    toggle_task_completion
)

app = Flask(__name__)

# HTML template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Todo App</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .task { border: 1px solid #ccc; padding: 10px; margin: 10px 0; border-radius: 4px; }
        .completed { background-color: #e0e0e0; }
        .form-group { margin: 10px 0; }
        input, textarea { padding: 5px; margin-left: 5px; width: 300px; }
        button { padding: 8px 15px; margin: 5px; background-color: #4CAF50; color: white; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background-color: #45a049; }
        .delete-btn { background-color: #f44336; }
        .delete-btn:hover { background-color: #d32f2f; }
        .toggle-btn { background-color: #008CBA; }
        .toggle-btn:hover { background-color: #007B9A; }
        .update-btn { background-color: #FF9800; }
        .update-btn:hover { background-color: #E68900; }
    </style>
</head>
<body>
    <h1>Todo App</h1>
    
    <!-- Add Task Form -->
    <div class="task-form">
        <h2>Add New Task</h2>
        <div class="form-group">
            <label for="title">Title:</label>
            <input type="text" id="title" required>
        </div>
        <div class="form-group">
            <label for="description">Description:</label>
            <textarea id="description"></textarea>
        </div>
        <button onclick="addTask()">Add Task</button>
    </div>
    
    <!-- Tasks List -->
    <div id="tasks-container">
        <h2>Your Tasks</h2>
        <div id="tasks-list"></div>
    </div>

    <script>
        // Fetch and display tasks on page load
        document.addEventListener('DOMContentLoaded', function() {
            fetchTasks();
        });

        function fetchTasks() {
            fetch('/api/tasks')
                .then(response => response.json())
                .then(tasks => {
                    const tasksContainer = document.getElementById('tasks-list');
                    tasksContainer.innerHTML = '';
                    
                    if (tasks.length === 0) {
                        tasksContainer.innerHTML = '<p>No tasks found.</p>';
                        return;
                    }
                    
                    tasks.forEach(task => {
                        const taskElement = document.createElement('div');
                        taskElement.className = 'task ' + (task.completed ? 'completed' : '');
                        taskElement.innerHTML = `
                            <h3>${task.completed ? '✓' : '○'} ${task.title}</h3>
                            <p><strong>ID:</strong> ${task.id}</p>
                            <p><strong>Description:</strong> ${task.description || 'No description'}</p>
                            <p><strong>Status:</strong> ${task.completed ? 'Completed' : 'Incomplete'}</p>
                            <button class="toggle-btn" onclick="toggleTask(${task.id})">${task.completed ? 'Mark Incomplete' : 'Mark Complete'}</button>
                            <button class="update-btn" onclick="updateTaskPrompt(${task.id})">Update</button>
                            <button class="delete-btn" onclick="deleteTask(${task.id})">Delete</button>
                        `;
                        tasksContainer.appendChild(taskElement);
                    });
                })
                .catch(error => console.error('Error fetching tasks:', error));
        }

        function addTask() {
            const title = document.getElementById('title').value;
            const description = document.getElementById('description').value;

            if (!title.trim()) {
                alert('Title is required');
                return;
            }

            fetch('/api/tasks', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    title: title,
                    description: description
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    alert('Error: ' + data.error);
                } else {
                    document.getElementById('title').value = '';
                    document.getElementById('description').value = '';
                    fetchTasks();
                }
            })
            .catch(error => console.error('Error adding task:', error));
        }

        function deleteTask(id) {
            if (confirm('Are you sure you want to delete this task?')) {
                fetch(`/api/tasks/${id}`, {
                    method: 'DELETE'
                })
                .then(response => {
                    if (response.ok) {
                        fetchTasks();
                    } else {
                        alert('Error deleting task');
                    }
                })
                .catch(error => console.error('Error deleting task:', error));
            }
        }

        function toggleTask(id) {
            fetch(`/api/tasks/${id}/toggle`, {
                method: 'PUT'
            })
            .then(response => {
                if (response.ok) {
                    fetchTasks();
                } else {
                    alert('Error toggling task');
                }
            })
            .catch(error => console.error('Error toggling task:', error));
        }

        function updateTaskPrompt(id) {
            // Find the task to get current values
            fetch('/api/tasks')
                .then(response => response.json())
                .then(tasks => {
                    const task = tasks.find(t => t.id === id);
                    if (task) {
                        const newTitle = prompt('Enter new title (current: ' + task.title + '):', task.title);
                        if (newTitle === null) return; // User cancelled
                        
                        const newDescription = prompt('Enter new description (current: ' + task.description + '):', task.description);
                        if (newDescription === null) return; // User cancelled
                        
                        updateTask(id, newTitle, newDescription);
                    }
                });
        }

        function updateTask(id, title, description) {
            fetch(`/api/tasks/${id}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    title: title,
                    description: description
                })
            })
            .then(response => {
                if (response.ok) {
                    fetchTasks();
                } else {
                    alert('Error updating task');
                }
            })
            .catch(error => console.error('Error updating task:', error));
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    """Serve the main HTML page."""
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """API endpoint to get all tasks."""
    tasks = get_all_tasks()
    return jsonify([{
        'id': task.id,
        'title': task.title,
        'description': task.description,
        'completed': task.completed
    } for task in tasks])

@app.route('/api/tasks', methods=['POST'])
def add_task():
    """API endpoint to add a new task."""
    data = request.get_json()
    title = data.get('title', '').strip()
    description = data.get('description', '').strip()
    
    try:
        task = create_task(title, description)
        return jsonify({
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'completed': task.completed
        })
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def modify_task(task_id):
    """API endpoint to update a task."""
    data = request.get_json()
    title = data.get('title')
    description = data.get('description')
    
    updated_task = update_task(task_id, title, description)
    if updated_task:
        return jsonify({
            'id': updated_task.id,
            'title': updated_task.title,
            'description': updated_task.description,
            'completed': updated_task.completed
        })
    else:
        return jsonify({'error': 'Task not found'}), 404

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def remove_task(task_id):
    """API endpoint to delete a task."""
    if delete_task(task_id):
        return jsonify({'message': 'Task deleted successfully'})
    else:
        return jsonify({'error': 'Task not found'}), 404

@app.route('/api/tasks/<int:task_id>/toggle', methods=['PUT'])
def toggle_task_status(task_id):
    """API endpoint to toggle task completion status."""
    task = toggle_task_completion(task_id)
    if task:
        return jsonify({
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'completed': task.completed
        })
    else:
        return jsonify({'error': 'Task not found'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)