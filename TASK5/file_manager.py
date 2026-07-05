# file_manager.py

import os
from task import Task

FILE_NAME = "data/tasks.txt"


def create_file():
    """
    Create tasks.txt if it doesn't exist.
    """

    if not os.path.exists(FILE_NAME):

        os.makedirs("data", exist_ok=True)

        with open(FILE_NAME, "w") as file:
            pass


def save_tasks(tasks):
    """
    Save all tasks to tasks.txt
    """

    try:

        with open(FILE_NAME, "w") as file:

            for task in tasks:

                file.write(task.to_file() + "\n")

    except Exception as e:

        print("\nError Saving File!")

        print(e)


def load_tasks():
    """
    Load tasks from tasks.txt
    """

    tasks = []

    create_file()

    try:

        with open(FILE_NAME, "r") as file:

            for line in file:

                line = line.strip()

                if line == "":
                    continue

                data = line.split("|")

                if len(data) >= 8:

                    task = Task(
                        data[0],
                        data[1],
                        data[2],
                        data[3],
                        data[4],
                        data[5],
                        data[6]
                    )

                    task.created_date = data[7]

                    tasks.append(task)

    except Exception as e:

        print("\nUnable to Read Database!")

        print(e)

    return tasks