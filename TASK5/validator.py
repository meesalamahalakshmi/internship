# validator.py

from datetime import datetime


def get_priority():

    while True:

        priority = input(
            "Priority (High/Medium/Low): "
        ).strip().title()

        if priority in ["High", "Medium", "Low"]:
            return priority

        print("Invalid Priority! Enter High, Medium or Low.")


def get_status():

    while True:

        status = input(
            "Status (Pending/Completed): "
        ).strip().title()

        if status in ["Pending", "Completed"]:
            return status

        print("Invalid Status!")


def get_due_date():

    while True:

        due = input(
            "Due Date (DD-MM-YYYY): "
        ).strip()

        try:

            datetime.strptime(due, "%d-%m-%Y")

            return due

        except ValueError:

            print("Invalid Date! Example: 15-07-2026")


def get_non_empty(message):

    while True:

        value = input(message).strip()

        if value != "":
            return value

        print("Field cannot be empty!")