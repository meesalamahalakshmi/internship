# analytics.py

from collections import Counter


def progress_bar(percent):

    filled = int(percent / 5)

    return "█" * filled + "░" * (20 - filled)


def analytics(tasks):

    print("\n" + "=" * 75)
    print("                    TASK ANALYTICS DASHBOARD")
    print("=" * 75)

    if len(tasks) == 0:

        print("\nNo Tasks Available.")
        return

    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if task.status.lower() == "completed"
    )

    pending = total - completed

    high = sum(
        1 for task in tasks
        if task.priority.lower() == "high"
    )

    medium = sum(
        1 for task in tasks
        if task.priority.lower() == "medium"
    )

    low = sum(
        1 for task in tasks
        if task.priority.lower() == "low"
    )

    categories = [task.category for task in tasks]

    counter = Counter(categories)

    completion = (completed / total) * 100

    print(f"Total Tasks          : {total}")
    print(f"Completed Tasks      : {completed}")
    print(f"Pending Tasks        : {pending}")

    print("\nPriority Distribution")
    print("-" * 30)

    print(f"High                 : {high}")
    print(f"Medium               : {medium}")
    print(f"Low                  : {low}")

    print("\nCompletion Progress")
    print("-" * 30)

    print(progress_bar(completion))

    print(f"{completion:.2f}% Completed")

    print("\nMost Used Category")

    print("-" * 30)

    print(counter.most_common(1)[0][0])

    print("\nTotal Categories :", len(counter))

    print("\nOldest Task :", tasks[0].task_id)

    print("Newest Task :", tasks[-1].task_id)

    print("=" * 75)