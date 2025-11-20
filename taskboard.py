import json

class Task:
    def __init__(self, title, due_date, priority, category, completed = False):
        self.title = title
        self.due_date = due_date
        self.priority = priority
        self.category = category
        self.completed = completed

    def mark_complete(self): # Mark task as complete
        self.completed = True

    def to_dict(self): # Convert task to dictionary
        return {
            "title": self.title,
            "due_date": self.due_date,
            "priority": self.priority,
            "category": self.category,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data): # Create task from dictionary
        return cls(
            title=data["title"],
            due_date=data["due_date"],
            priority=data["priority"],
            category=data["category"],
            completed=data["completed"]
        )
    
class Task_Manager:
    def __init__(self, tasks = None):
        self.tasks = tasks if tasks is not None else []
    
    def add_task(self, task): # Add a new task
        self.tasks.append(task)

    def remove_task(self, task): # Remove a task
        self.tasks.remove(task)

    def get_tasks(self): # Get all tasks
        return self.tasks
    
    def get_pending_tasks(self): # Get pending tasks
        return [task for task in self.tasks if not task.completed]
    
    def get_completed_tasks(self): # Get completed tasks
        return [task for task in self.tasks if task.completed]
    
    def get_tasks_by_category(self, category): # Get tasks by category
        return [task for task in self.tasks if task.category == category]
    
    def get_tasks_by_priority(self, priority): # Get tasks by priority
        return [task for task in self.tasks if task.priority == priority]
    
    def get_overdue_tasks(self, current_date): # Get overdue tasks
        return [task for task in self.tasks if task.due_date < current_date and not task.completed]
    
    def load_tasks(self):
        try :
            with open("tasks.json", "r") as f:
                task_data = json.load(f)
            self.tasks = [Task.from_dict(td) for td in task_data]
        except FileNotFoundError:
            with open("tasks.json", "w") as f:
                json.dump([], f, indent=4)
            self.tasks = []

    def save_tasks(self):
        with open("tasks.json", "w") as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4)

    def clear_tasks(self): # Clear all tasks
        self.tasks = []


manager = Task_Manager()

while True:
    print("\n--- Task Manager ---")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. Show All Tasks")
    print("4. Show Pending Tasks")
    print("5. Show Completed Tasks")
    print("6. Show Tasks by Category")
    print("7. Show Tasks by Priority")
    print("8. Show Overdue Tasks")
    print("9. Save Tasks")
    print("10. Load Tasks")
    print("11. Clear All Tasks")
    print("0. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        title = input("Task title: ")
        category = input("Category: ")
        priority = input("Priority: ").capitalize()
        while priority not in ["Low", "Medium", "High"]:
            print("Invalid priority. Please enter Low, Medium, or High.")
            priority = input("Priority: ")
        due_date = input("Due date (YYYY-MM-DD): ")
        completed = False
        task = Task(title, category=category, priority=priority, due_date=due_date, completed=completed)
        manager.add_task(task)
        print(f"Task '{title}' added.")

    elif choice == "2":
        title = input("Title of task to remove: ")
        task_to_remove = next((t for t in manager.get_tasks() if t.title == title), None)
        if task_to_remove:
            manager.remove_task(task_to_remove)
            print(f"Task '{title}' removed.")
        else:
            print("Task not found.")

    elif choice == "3":
        print("All tasks:")
        for t in manager.get_tasks():
            print(t.to_dict())

    elif choice == "4":
        print("Pending tasks:")
        for t in manager.get_pending_tasks():
            print(t.to_dict())

    elif choice == "5":
        print("Completed tasks:")
        for t in manager.get_completed_tasks():
            print(t.to_dict())

    elif choice == "6":
        category = input("Enter category: ")
        print(f"Tasks in category '{category}':")
        for t in manager.get_tasks_by_category(category):
            print(t.to_dict())

    elif choice == "7":
        priority = input("Enter priority: ")
        print(f"Tasks with priority '{priority}':")
        for t in manager.get_tasks_by_priority(priority):
            print(t.to_dict())

    elif choice == "8":
        current_date = input("Enter current date (YYYY-MM-DD): ")
        print(f"Overdue tasks as of {current_date}:")
        for t in manager.get_overdue_tasks(current_date):
            print(t.to_dict())

    elif choice == "9":
        manager.save_tasks()
        print("Tasks saved to tasks.json.")

    elif choice == "10":
        manager.load_tasks()
        print("Tasks loaded from tasks.json.")

    elif choice == "11":
        print("Are you sure you want to clear all tasks? (yes/no)")
        confirm = input().lower()
        if confirm == "yes":
            manager.clear_tasks()
            print("All tasks cleared.")
        else:
            print("Clear tasks cancelled.")

    elif choice == "0":
        print("Are you sure you want to exit? (yes/no)")
        confirm = input().lower()
        if confirm == "yes":
            manager.save_tasks()
            break
        else:
            print("Exit cancelled.")
    else:
        print("Invalid choice. Try again.")

