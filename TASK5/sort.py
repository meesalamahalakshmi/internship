# sort.py

def sort_tasks(tasks):

    tasks.sort(key=lambda task: task.name.lower())

    print("\nTasks Sorted by Name Successfully!")

    return tasks


def sort_by_priority(tasks):

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    tasks.sort(
        key=lambda task: priority_order.get(task.priority, 4)
    )

    print("\nTasks Sorted by Priority Successfully!")

    return tasks


def sort_by_due_date(tasks):

    tasks.sort(key=lambda task: task.due_date)

    print("\nTasks Sorted by Due Date Successfully!")

    return tasks


def sort_by_status(tasks):

    tasks.sort(key=lambda task: task.status.lower())

    print("\nTasks Sorted by Status Successfully!")

    return tasks


def sort_menu(tasks):

    print("\n" + "=" * 60)
    print("SORT TASKS")
    print("=" * 60)

    print("1. Sort by Task Name")
    print("2. Sort by Priority")
    print("3. Sort by Due Date")
    print("4. Sort by Status")

    choice = input("\nEnter Choice : ")

    if choice == "1":

        sort_tasks(tasks)

    elif choice == "2":

        sort_by_priority(tasks)

    elif choice == "3":

        sort_by_due_date(tasks)

    elif choice == "4":

        sort_by_status(tasks)

    else:

        print("\nInvalid Choice!")

        return

    print("\nSorted Task List\n")

    for task in tasks:

        task.display()