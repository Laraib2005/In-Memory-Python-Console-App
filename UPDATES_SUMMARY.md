# Todo Console Application - JSON Persistence Update

## Summary of Changes

The Todo Console Application has been successfully updated to persist tasks in a JSON file instead of keeping them in memory only. This update includes all the functionality requested in the requirements.

## Key Changes Made

### 1. JSON Persistence Implementation
- **File**: `src/services/task_manager.py`
- Added JSON loading and saving functionality
- Tasks are now automatically loaded from `data/tasks.json` on startup
- Tasks are automatically saved to `data/tasks.json` after every operation (add, update, delete, complete/incomplete)
- If the JSON file doesn't exist, it's created automatically with empty tasks

### 2. Interactive Menu Mode
- **File**: `src/main.py`
- Removed command-line argument parsing
- Implemented interactive menu system with options 1-7:
  1. Add Task
  2. View All Tasks
  3. Update Task
  4. Delete Task
  5. Mark Task Complete
  6. Mark Task Incomplete
  7. Exit
- Improved user experience with clear prompts and feedback

### 3. Data Directory Creation
- Created `data/` directory to store `tasks.json`
- Automatic directory creation if it doesn't exist

### 4. Updated Documentation
- **File**: `README.md`
- Updated to reflect new interactive mode
- Updated to reflect JSON persistence functionality
- Updated usage instructions

## Technical Details

### TaskManager Class Updates
- Added `load_tasks()` method to read from JSON file
- Added `save_tasks()` method to write to JSON file
- Modified all mutation methods (add, update, delete, complete, incomplete) to call `save_tasks()` after operations
- Enhanced error handling for JSON file operations

### Data Structure
The JSON file contains:
```json
{
  "next_id": 5,
  "tasks": [
    {
      "id": 1,
      "title": "Sample Task",
      "description": "Sample description",
      "completed": false
    }
  ]
}
```

## Files Modified
1. `src/services/task_manager.py` - Added JSON persistence
2. `src/main.py` - Changed to interactive menu mode
3. `README.md` - Updated documentation
4. Created `data/` directory

## Run Command
The application is now run with:
```
python -m src.main
```

## Features Maintained
- ADD TASK: Add tasks with required title and optional description
- VIEW TASKS: List all tasks with ID, title, description, and status
- UPDATE TASK: Update task details using task ID
- DELETE TASK: Remove tasks using task ID
- MARK TASK COMPLETE/INCOMPLETE: Toggle completion status

## New Features Added
- JSON file persistence (data/tasks.json)
- Automatic file creation if it doesn't exist
- Data retention between application sessions
- Interactive menu interface