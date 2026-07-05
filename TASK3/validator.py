# validator.py

def get_priority():

    while True:

        priority = input("Priority (High/Medium/Low): ").title()

        if priority in ["High", "Medium", "Low"]:
            return priority

        print("Invalid Priority!")


def get_status():

    while True:

        status = input("Status (Pending/Completed): ").title()

        if status in ["Pending", "Completed"]:
            return status

        print("Invalid Status!")