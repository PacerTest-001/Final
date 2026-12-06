from datetime import date

class Task:
    def __init__(self, task_name: str):
        self.date = date.today
        self.name = task_name
        self.discription = "-none-"

        self.completed = False
        self.urgent = False
        self.diff = 0

    def complete_toggle(self):
        self.completed = not self.completed

    def urgent_toggle(self):
        self.urgent = not self.urgent

    def set_diff(self, difficulty: int):
        self.diff = difficulty