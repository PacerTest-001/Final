from .task_class import Task

class Tab:
    def __init__(self, tab_name: str):
        self.tasks: list[Task] = []
        self.name = tab_name

    def add_task(self, task: Task):
        # if self.has_task(task):
        #     return
        self.tasks.append(task)

    def remove_task(self, task: Task):
        self.tasks.remove(task)

    def has_task(self, task: Task):
        task_found = False

        for task in self.tasks:
            if task == task:
                task_found = True
                break

        return task_found

    def swap_task(self, task_1: Task, task_2: Task):
        index_1 = self.tasks.index(task_1)
        index_2 = self.tasks.index(task_2)

        self.tasks[index_1], self.tasks[index_2] = self.tasks[index_2], self.tasks[index_1]