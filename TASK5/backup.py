# backup.py

import os
import shutil
from datetime import datetime


def backup_tasks(tasks=None):
    """
    Creates a backup of tasks.txt
    """

    source = "data/tasks.txt"
    destination = "data/backup.txt"

    try:

        if not os.path.exists("data"):
            os.makedirs("data")

        if not os.path.exists(source):

            print("\nNo tasks file found to backup.")
            return

        shutil.copy(source, destination)

        print("\n" + "=" * 65)
        print("BACKUP COMPLETED SUCCESSFULLY")
        print("=" * 65)

        print("Source File      :", source)
        print("Backup File      :", destination)
        print("Backup Date/Time :", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

        print("=" * 65)

    except Exception as e:

        print("\nBackup Failed!")
        print("Reason :", e)