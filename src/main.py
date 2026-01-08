"""
Todo Console Application
An interactive console application for managing tasks with JSON persistence
"""
from typing import Optional
from src.services.task_manager import TaskManager
from src.utils.display_utils import format_task_list


class TodoApp:
    """
    Main application class that handles interactive menu interface and user interactions
    """
    def __init__(self):
        self.task_manager = TaskManager()

    def display_menu(self) -> None:
        """
        Display the main menu options
        """
        print("\n" + "="*50)
        print("TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print("="*50)

    def get_int_input(self, prompt: str) -> Optional[int]:
        """
        Safely get integer input from user
        """
        try:
            value = input(prompt)
            if value.strip() == "":
                return None
            return int(value)
        except ValueError:
            print("Error: Please enter a valid number.")
            return None

    def add_task(self) -> None:
        """
        Add a new task interactively
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title (required): ").strip()

        if not title:
            print("Error: Task title is required.")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:
            description = None

        try:
            task = self.task_manager.add_task(title, description)
            print(f"\nTask added successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
            print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_tasks(self) -> None:
        """
        Display all tasks
        """
        print("\n--- All Tasks ---")
        tasks = self.task_manager.get_all_tasks()
        if tasks:
            print(format_task_list(tasks))
        else:
            print("No tasks found.")

    def update_task(self) -> None:
        """
        Update an existing task
        """
        print("\n--- Update Task ---")
        task_id = self.get_int_input("Enter task ID to update: ")
        if task_id is None:
            return

        # Check if task exists
        existing_task = self.task_manager.get_task_by_id(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current task: {existing_task.title}")
        if existing_task.description:
            print(f"Current description: {existing_task.description}")

        new_title = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ").strip()
        if new_title == "":
            new_title = None

        new_description = input(f"Enter new description (current: '{existing_task.description or 'None'}', press Enter to keep current): ").strip()
        if new_description == "":
            new_description = None

        try:
            updated_task = self.task_manager.update_task(task_id, new_title, new_description)
            if updated_task:
                print(f"\nTask updated successfully!")
                print(f"ID: {updated_task.id}")
                print(f"Title: {updated_task.title}")
                if updated_task.description:
                    print(f"Description: {updated_task.description}")
                print(f"Status: {'Complete' if updated_task.completed else 'Incomplete'}")
            else:
                print(f"Error: Failed to update task with ID {task_id}.")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self) -> None:
        """
        Delete a task
        """
        print("\n--- Delete Task ---")
        task_id = self.get_int_input("Enter task ID to delete: ")
        if task_id is None:
            return

        success = self.task_manager.delete_task(task_id)
        if success:
            print(f"Task with ID {task_id} deleted successfully!")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def complete_task(self) -> None:
        """
        Mark a task as complete
        """
        print("\n--- Mark Task Complete ---")
        task_id = self.get_int_input("Enter task ID to mark complete: ")
        if task_id is None:
            return

        task = self.task_manager.mark_task_complete(task_id)
        if task:
            print(f"Task marked as complete!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def incomplete_task(self) -> None:
        """
        Mark a task as incomplete
        """
        print("\n--- Mark Task Incomplete ---")
        task_id = self.get_int_input("Enter task ID to mark incomplete: ")
        if task_id is None:
            return

        task = self.task_manager.mark_task_incomplete(task_id)
        if task:
            print(f"Task marked as incomplete!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            if task.description:
                print(f"Description: {task.description}")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def run(self) -> None:
        """
        Run the interactive application
        """
        print("Welcome to the Todo Application!")
        print("Tasks are automatically saved to data/tasks.json")

        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-7): ").strip()

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.complete_task()
            elif choice == '6':
                self.incomplete_task()
            elif choice == '7':
                print("\nThank you for using the Todo Application!")
                break
            else:
                print("\nInvalid choice. Please enter a number between 1 and 7.")

            # Pause to let user see the result before showing menu again
            input("\nPress Enter to continue...")


def main():
    """
    Main function to run the application
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()