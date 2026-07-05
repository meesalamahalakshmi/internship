

class Task:

    def __init__(self, task_id, name, description, priority, due_date):

        self.task_id = task_id
        self.name = name
        self.description = description
        self.priority = priority
        self.due_date = due_date
        self.status = "Pending"

    def display(self):

        print(
            f"{self.task_id:<5}"
            f"{self.name:<20}"
            f"{self.priority:<12}"
            f"{self.due_date:<15}"
            f"{self.status}"
        )