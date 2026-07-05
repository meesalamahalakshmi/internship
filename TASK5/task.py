# task.py

from datetime import datetime
from id_generator import generate_task_id

class Task:

        def __init__(self,
                    task_id,
                    name,
                    description,
                    category,
                    priority,
                    due_date,
                    status,
                    created_date):

            self.task_id = task_id
            self.name = name
            self.description = description
            self.category = category
            self.priority = priority
            self.due_date = due_date
            self.status = status
            self.created_date = created_date

            # self.created_date = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        def display(self):

            print("=" * 65)

            print("Task ID       :", self.task_id)
            print("Task Name     :", self.name)
            print("Description   :", self.description)
            print("Category      :", self.category)
            print("Priority      :", self.priority)
            print("Due Date      :", self.due_date)
            print("Status        :", self.status)
            print("Created Date  :", self.created_date)

            print("=" * 65)

        def to_file(self):

            return (
                f"{self.task_id}|"
                f"{self.name}|"
                f"{self.description}|"
                f"{self.category}|"
                f"{self.priority}|"
                f"{self.due_date}|"
                f"{self.status}|"
                f"{self.created_date}"
            )