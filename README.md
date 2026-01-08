# Phase I – Todo Console Application with JSON Persistence

A command-line Python application for managing tasks with JSON file persistence. This application allows users to add, view, update, delete, and mark tasks as complete/incomplete through an interactive menu interface.

## Project Overview

The Todo Console Application is a hackathon project built using Python 3.13+. It follows a spec-driven development approach and implements a clean, modular architecture with clear separation of concerns. The application stores all tasks in a JSON file (data/tasks.json) for persistence between sessions.

### Features

- **ADD TASK**: Add a task with required title and optional description
- **VIEW TASKS**: List all tasks with ID, title, description, and completion status
- **UPDATE TASK**: Update task title and/or description using task ID
- **DELETE TASK**: Delete a task using task ID
- **MARK TASK COMPLETE/INCOMPLETE**: Toggle completion status using task ID
- **JSON Persistence**: All tasks are automatically saved to and loaded from data/tasks.json

### Architecture

The application follows a layered architecture:
- **Models**: Data structures and task entities
- **Services**: Business logic for task management operations with JSON persistence
- **Utils**: Helper functions and utilities
- **Main**: Interactive menu interface and application entry point

## UV Setup Instructions

1. Install UV (if not already installed):
   ```bash
   pip install uv
   ```

2. Navigate to the project directory:
   ```bash
   cd phase-1-todo-app
   ```

3. Create a virtual environment:
   ```bash
   uv venv
   ```

4. Activate the virtual environment:
   ```bash
   # On Windows
   .venv\Scripts\activate

   # On macOS/Linux
   source .venv/bin/activate
   ```

5. Install dependencies (if any):
   ```bash
   uv pip install -r requirements.txt
   ```

## How to Run the Application

### Interactive Mode

1. Ensure you're in the project root directory
2. Run the application using Python:
   ```bash
   python -m src.main
   ```

The application will start in interactive mode with a menu system:

```
==================================================
TODO APPLICATION
==================================================
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
==================================================
```

### Functionality

- **Add Task**: Enter a title (required) and description (optional)
- **View All Tasks**: See all tasks with their status (X for complete, O for incomplete)
- **Update Task**: Modify existing task title or description
- **Delete Task**: Remove a task by its ID
- **Mark Task Complete/Incomplete**: Toggle the completion status

## File Structure

The application automatically manages the following file:
- `data/tasks.json`: Stores all tasks with their properties (created automatically)

## Project Structure

```
phase-1-todo-app/
├── src/
│   ├── main.py              # Main application entry point (interactive menu)
│   ├── models/
│   │   └── task.py          # Task data model
│   ├── services/
│   │   └── task_manager.py  # Task management with JSON persistence
│   └── utils/
│       └── display_utils.py # Utility functions for display formatting
├── data/
│   └── tasks.json           # Task data persistence file
├── specs/
│   └── history/             # Project specifications
├── README.md               # This file
├── CLAUDE.md               # Claude Code rules
└── sp.constitution.md      # Project constitution
```

## Error Handling

The application handles invalid inputs gracefully and provides informative error messages. It will not crash on invalid input and follows robust error handling practices throughout.

## Technology Stack

- Python 3.13+
- UV for environment management
- Standard Python libraries only (no external dependencies)
- JSON for data persistence
- Interactive menu interface