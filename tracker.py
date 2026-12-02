import json
import os


# CUSTOM EXCEPTION
class TaskNotFoundError(Exception):
    pass


class Task:
    def __init__(self, task_id: int, title: str, priority: str, status: str = "Pending"):
        self.task_id = task_id
        self.title = title
        self.priority = priority
        self.status = status

    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "priority": self.priority,
            "status": self.status,
        }


class TaskManager:
    def __init__(self, filename: str = "tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        # FILE HANDLING & EXCEPTION HANDLING
        if not os.path.exists(self.filename):
            self.tasks = []
            return
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.tasks = [Task(**item) for item in data]
        except (json.JSONDecodeError, IOError):
            self.tasks = []

    def save_tasks(self):
        with open(self.filename, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def add_task(self, title: str, priority: str) -> Task:
        if not title.strip():
            raise ValueError("Task title cannot be empty.")
        if priority not in ("Low", "Medium", "High"):
            raise ValueError("Priority must be Low, Medium, or High.")

        new_id = len(self.tasks) + 1
        task = Task(new_id, title.strip(), priority)
        self.tasks.append(task)
        self.save_tasks()
        return task

    def complete_task(self, task_id: int):
        for task in self.tasks:
            if task.task_id == task_id:
                task.status = "Completed"
                self.save_tasks()
                return
        raise TaskNotFoundError(f"Task with ID {task_id} not found.")

    def get_pending_tasks(self) -> list:
        return [task for task in self.tasks if task.status == "Pending"]


if __name__ == "__main__":
    manager = TaskManager()
    while True:
        print("\n1. Add Task  2. Complete Task  3. View Pending  4. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                title = input("Enter task title: ")
                priority = input("Enter priority (Low/Medium/High): ").capitalize()
                task = manager.add_task(title, priority)
                print(f"Added Task #{task.task_id}: {task.title}")
            elif choice == "2":
                tid = int(input("Enter Task ID to complete: "))
                manager.complete_task(tid)
                print("Task marked as Completed!")
            elif choice == "3":
                pending = manager.get_pending_tasks()
                if not pending:
                    print("No pending tasks.")
                for t in pending:
                    print(f"[{t.task_id}] {t.title} ({t.priority})")
            elif choice == "4":
                break
            else:
                print("Invalid option. Choose 1-4.")
        except (ValueError, TaskNotFoundError) as e:
            print(f"Error: {e}")
