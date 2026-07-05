# dashboard.py

from datetime import datetime


def dashboard(tasks):

    print("=" * 70)
    print("                     DASHBOARD")
    print("=" * 70)

    total = len(tasks)

    completed = 0
    pending = 0

    high = 0
    medium = 0
    low = 0

    for task in tasks:

        if task.status.lower() == "completed":
            completed += 1
        else:
            pending += 1

        if task.priority.lower() == "high":
            high += 1

        elif task.priority.lower() == "medium":
            medium += 1

        else:
            low += 1

    print("Today's Date :", datetime.now().strftime("%d-%m-%Y"))

    print("\nTotal Tasks      :", total)
    print("Completed Tasks  :", completed)
    print("Pending Tasks    :", pending)

    print("\nPriority Summary")
    print("-----------------------------")
    print("High   :", high)
    print("Medium :", medium)
    print("Low    :", low)

    print("=" * 70)