# utils.py

def line():
    print("=" * 70)


def title():

    line()

    print("        TASKFLOW PRO")
    print(" Console Task Management System")

    line()


def menu():

    print("""
1. Add Task

2. View Tasks

3. Update Task

4. Delete Task

5. Exit
""")

    line()


def success():

    print("\nOperation Completed Successfully!")

    line()


def invalid():

    print("\nInvalid Choice!")

    line()


def goodbye():

    line()

    print("Thank You For Using TaskFlow Pro")

    print("Submitted for Cognifyz Technologies")

    line()