# report.py

def report(tasks):

    print("\n" + "=" * 65)
    print("TASK REPORT")
    print("=" * 65)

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

        elif task.priority.lower() == "low":
            low += 1

    print("Total Tasks      :", total)
    print("Completed Tasks  :", completed)
    print("Pending Tasks    :", pending)

    print()

    print("High Priority    :", high)
    print("Medium Priority  :", medium)
    print("Low Priority     :", low)

    print("=" * 65)