from datetime import datetime
import json

today = datetime.today().date()
tasks = []

def load_tasks():
    global tasks

    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)

    except FileNotFoundError:
        tasks = []

load_tasks()

def add_task():
    title = input("Enter task name:").strip()
    if not title:
        print("Task name cannot be empty.")
        return
    has_deadline = input("Does this task have a deadline? (y/n): ")
    if has_deadline == "y":
        deadline = input("Enter deadline (YYYY-MM-DD): ")
    else:
        deadline = None
    task = {"title": title, "deadline": deadline, "completed": False}
    tasks.append(task)
    save_tasks()

def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\n--- Tasks ---")

    for index, task in enumerate(tasks, start=1):

        status = "[✓]" if task["completed"] else "[ ]"

        deadline = task["deadline"]

        if deadline is None:
            deadline = "No deadline"

        task_status = get_task_status(task)

        print(
            f"{index}. {status} "
            f"{task['title']} "
            f"\n Deadline: {deadline}"
            f"\n {task_status}"
        )

    
def get_task_status(task):
    if task["completed"]:
        return "Completed"
    elif task["deadline"] is not None:
        try:
            deadline_date = datetime.strptime(task["deadline"], "%Y-%m-%d").date()
            days = (deadline_date - today).days
            if days < 0:
                return "Overdue, %d days ago" % abs(days)
            elif days <= 2:
                return "due soon, %d days left" % days
            else:
                return "Pending, %d days left" % days
        except ValueError:
            return "Invalid deadline format"
    else:
        return "no deadline"


def delete_task():
    view_tasks()
    if tasks:
        task_num = int(input("Enter the number of the task to delete:"))
        if 1 <= task_num <= len(tasks):
            del tasks[task_num - 1]
            save_tasks()
            print("Task deleted.")
        else:
            print("Invalid task number.")

def toggle_completed():
    view_tasks()
    if tasks:
        task_num = int(input("Enter the number of the task to toggle completion status:"))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = not tasks[task_num - 1]["completed"]
            save_tasks()
            print("Task completion status toggled.")
        else:
            print("Invalid task number.")

def update_task():
    view_tasks()
    if tasks:
        task_num = int(input("Enter the number of the task to update:"))
        if 1 <= task_num <= len(tasks):
            task = tasks[task_num - 1]
            print("would you like to update the title or deadline?")
            update_title = input("Update title? (y/n): ")
            if update_title == "y":
                new_title = input(f"Enter new title for '{task['title']}': ").strip()
                if new_title:
                    task['title'] = new_title
                    save_tasks()
            update_deadline = input("Update deadline? (y/n): ")
            if update_deadline == "y":
                new_deadline = input(f"Enter new deadline for '{task['title']}': ").strip()
                if new_deadline:
                    task['deadline'] = new_deadline
                    save_tasks()
            print("Task updated.")
        else:
            print("Invalid task number.")

def show_pending_tasks():
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
        return

    print("\n--- Pending Tasks ---")
    for index, task in enumerate(pending_tasks, start=1):
        deadline = task["deadline"] or "No deadline"
        print(f"{index}. {task['title']} (Deadline: {deadline})")

def save_tasks():
    with open("tasks.json", "w") as f:
        json.dump(tasks, f, indent=4)



while True:
    print("\nTask Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Toggle Completion Status")
    print("5. Update Task")
    print("6. Show Pending Tasks")
    print("7. Exit")
    choice = input("Choose an option:")
        
    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        delete_task()
    elif choice == '4':
        toggle_completed()
    elif choice == '5':
        update_task()
    elif choice == '6':
        show_pending_tasks()
    elif choice == '7':
        print("Exiting Task Manager.")
        break
    else:
        print("Invalid option. Please try again.")