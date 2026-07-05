# logger.py

from datetime import datetime
import os


def log_activity(action):

    if not os.path.exists("logs"):

        os.makedirs("logs")

    with open("logs/activity.log", "a") as file:

        file.write("=" * 60 + "\n")

        file.write(datetime.now().strftime("%d-%m-%Y %I:%M:%S %p") + "\n")

        file.write(action + "\n")