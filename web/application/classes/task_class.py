from datetime import date

class Task:
    def __init__(self, task_name: str):
        self.name = task_name
        self.description = "-None-"
        self.urgent = False
        self.date_added = str(date.today())