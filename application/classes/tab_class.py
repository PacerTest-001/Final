from datetime import date
from task_class import Task

class Tab:
    def __init__(self, tab_name: str):
        self.date = date.today
        self.name = tab_name

        self.tasks: list["Task"] = []

    def add_task(self, task_name: str):
        if self.find_task(task_name) != None:
            raise NotImplementedError
        self.tasks.append(Task(task_name))

    def remove_task(self, task_name: str):
        found_task = self.find_task(task_name)
        if found_task == None:
            raise LookupError

        self.tasks.remove(found_task)

    def find_task(self, task_name):
        searched_task = None

        for task in self.tasks:
            if task.name == task_name:
                searched_task = task
                break

        return searched_task
        