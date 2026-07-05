# task_manager.py

from task import Task
from validator import get_priority, get_status

tasks = []


def add_task():

    task_id = len(tasks) + 1

    name = input("Task Name : ")

    description = input("Description : ")

    priority = get_priority()

    due_date = input("Due Date : ")

    task = Task(task_id, name, description, priority, due_date)

    tasks.append(task)

    print("\nTask Added Successfully!")


def view_tasks():

    if len(tasks) == 0:

        print("\nNo Tasks Found.")

        return

    print()

    print(f"{'ID':<5}{'Task Name':<20}{'Priority':<12}{'Due Date':<15}Status")

    print("-" * 70)

    for task in tasks:

        task.display()


def update_task():

    if len(tasks) == 0:

        print("\nNo Tasks Available.")

        return

    task_id = int(input("Enter Task ID: "))

    for task in tasks:

        if task.task_id == task_id:

            task.name = input("New Task Name : ")

            task.description = input("New Description : ")

            task.priority = get_priority()

            task.due_date = input("New Due Date : ")

            task.status = get_status()

            print("\nTask Updated Successfully!")

            return

    print("\nTask Not Found.")


def delete_task():

    if len(tasks) == 0:

        print("\nNo Tasks Available.")

        return

    task_id = int(input("Enter Task ID: "))

    for task in tasks:

        if task.task_id == task_id:

            tasks.remove(task)

            print("\nTask Deleted Successfully!")

            return

    print("\nTask Not Found.")