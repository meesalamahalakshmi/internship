# main.py

from file_manager import load_tasks
from task_manager import (
    add_task,
    view_tasks,
    update_task,
    delete_task
)

from utils import *
from sort import sort_tasks
from search import search_task
from report import report
from analytics import analytics
from backup import backup_tasks
from login import login
from loading import loading
from dashboard import dashboard



def main():

    # Load tasks from file
    
    
    if not login():
        return 
    
    loading()
    tasks = load_tasks()
    dashboard(tasks)

    input("\nPress Enter to Continue...")

    while True:

        title_screen()
        menu_screen()

        choice = input("Enter Your Choice (1-9): ")

        # ADD TASK
        if choice == "1":

            add_task(tasks)

        # VIEW TASKS
        elif choice == "2":

            view_tasks(tasks)

        # UPDATE TASK
        elif choice == "3":

            update_task(tasks)

        # DELETE TASK
        elif choice == "4":

            delete_task(tasks)

        # SEARCH TASK
        elif choice == "5":

            search_task(tasks)

        # SORT TASKS
        elif choice == "6":

            sort_tasks(tasks)

        # TASK REPORT
        elif choice == "7":

            report(tasks)

        # BACKUP
        elif choice == "8":

            backup_tasks(tasks)

        # EXIT
        elif choice == "9":

            goodbye()
            break

        else:

            error("Invalid Choice! Please enter 1 to 9.")

        input("\nPress Enter to Continue...")


if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nProgram Interrupted by User.")

    except Exception as e:

        print("\nUnexpected Error!")
        print(e)