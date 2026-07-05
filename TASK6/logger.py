# logger.py

import os
from datetime import datetime


LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "activity.log")


def log_activity(message):

    # Create logs folder if it doesn't exist
    os.makedirs(LOG_FOLDER, exist_ok=True)

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    with open(LOG_FILE, "a", encoding="utf-8") as file:

        file.write(f"[{current_time}] {message}\n")