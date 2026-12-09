# import time for creation time.
from datetime import date

class Task:
    """
    This class is JUST used for holding info.
    """

    def __init__(self, task_name: str):
        self.name = task_name
        self.description = "-None-"
        self.urgent = False
        self.date_added = str(date.today())