# main.py

from utils import *
from task_manager import *


def main():

    while True:

        title()

        menu()

        choice = input("Enter Choice : ")

        if choice == "1":

            add_task()

        elif choice == "2":

            view_tasks()

        elif choice == "3":

            update_task()

        elif choice == "4":

            delete_task()

        elif choice == "5":

            goodbye()

            break

        else:

            invalid()

        input("\nPress Enter to Continue...")


if __name__ == "__main__":

    main()