# task_manager.py

from datetime import datetime
from task import Task
from file_manager import save_tasks
from logger import log_activity
from id_generator import generate_task_id


# ============================================================
# ADD TASK
# ============================================================

def add_task(tasks):

    print("\n" + "=" * 60)
    print("ADD NEW TASK")
    print("=" * 60)

    task_id = generate_task_id(tasks)

    print(f"Task ID           : {task_id}")

    # Task Name
    while True:

        name = input("Task Name         : ").strip()

        if name != "":
            break

        print("Task Name cannot be empty!")

    # Description
    description = input("Description       : ").strip()

    # Category
    category = input("Category          : ").strip()

    # Priority
    while True:

        priority = input("Priority (High/Medium/Low): ").title()

        if priority in ["High", "Medium", "Low"]:
            break

        print("Enter High, Medium or Low.")

    # Due Date
    due_date = input("Due Date (DD-MM-YYYY): ")

    status = "Pending"

    created_date = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    task = Task(
        task_id,
        name,
        description,
        category,
        priority,
        due_date,
        status,
        created_date
    )

    tasks.append(task)

    save_tasks(tasks)

    log_activity(f"Task Added : {task.task_id}")

    print("\nTask Added Successfully!")


# ============================================================
# VIEW TASKS
# ============================================================

def view_tasks(tasks):

    print("\n" + "=" * 70)
    print("ALL TASKS")
    print("=" * 70)

    if len(tasks) == 0:

        print("\nNo Tasks Available.")

        return

    for task in tasks:

        task.display()


# ============================================================
# UPDATE TASK
# ============================================================

def update_task(tasks):

    print("\n" + "=" * 60)
    print("UPDATE TASK")
    print("=" * 60)

    task_id = input("Enter Task ID : ").upper()

    for task in tasks:

        if task.task_id.upper() == task_id:

            print("\nLeave blank to keep existing value.\n")

            name = input(f"Task Name ({task.name}) : ").strip()

            if name != "":
                task.name = name

            description = input(f"Description ({task.description}) : ").strip()

            if description != "":
                task.description = description

            category = input(f"Category ({task.category}) : ").strip()

            if category != "":
                task.category = category

            priority = input(f"Priority ({task.priority}) : ").strip()

            if priority != "":
                task.priority = priority.title()

            due_date = input(f"Due Date ({task.due_date}) : ").strip()

            if due_date != "":
                task.due_date = due_date

            status = input(f"Status ({task.status}) : ").strip()

            if status != "":
                task.status = status.title()

            save_tasks(tasks)

            log_activity(f"Task Updated : {task.task_id}")

            print("\nTask Updated Successfully!")

            return

    print("\nTask Not Found!")


# ============================================================
# DELETE TASK
# ============================================================

def delete_task(tasks):

    print("\n" + "=" * 60)
    print("DELETE TASK")
    print("=" * 60)

    task_id = input("Enter Task ID : ").upper()

    for task in tasks:

        if task.task_id.upper() == task_id:

            confirm = input(
                f"Delete '{task.name}' ? (yes/no): "
            ).lower()

            if confirm == "yes":

                tasks.remove(task)

                save_tasks(tasks)

                log_activity(f"Task Deleted : {task.task_id}")

                print("\nTask Deleted Successfully!")

            else:

                print("\nDelete Cancelled.")

            return

    print("\nTask Not Found!")