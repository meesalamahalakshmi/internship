# search.py

def search_task(tasks):

    print("\n" + "=" * 65)
    print("SEARCH TASK")
    print("=" * 65)

    if len(tasks) == 0:

        print("\nNo Tasks Available.")
        return

    keyword = input(
        "\nSearch by ID, Name, Category, Priority or Status : "
    ).lower()

    found = False

    for task in tasks:

        if (
            keyword in task.task_id.lower()
            or keyword in task.name.lower()
            or keyword in task.category.lower()
            or keyword in task.priority.lower()
            or keyword in task.status.lower()
        ):

            task.display()

            found = True

    if not found:

        print("\nNo Matching Task Found.")