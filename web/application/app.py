from .classes import tab_class
from .classes import task_class
from pathlib import Path
import json

class App:
    def __init__(self):
        self.tabs: list[tab_class.Tab] = []
        self.current_tab = None
        self.current_data_path = Path(__file__).parent / "data.json"
        self.current_data = None

    def run(self):
        self.load()

        amount = 0
        for i in self.tabs:
            amount += 1

        if amount > 0:
            for i in self.tabs:
                self.inspect_tab(i.name)
                break

    def inspect_tab(self, tab_name: str):
        if not self.has_tab(tab_name):
            raise "No tab found!"

        get_tab = None
        for data in self.tabs:
            if data.name == tab_name:
                get_tab = data

        self.current_tab = get_tab

    def add_task(self, task_name: str):
        new_task = task_class.Task(task_name)
        new_task.description = "-EMPTY-"

        for tab in self.tabs:
            if self.current_tab.name == tab.name:
                tab.add_task(new_task)

        self.save()

    def remove_task(self, task_name: str):
        found_task = None
        for task in self.current_tab.tasks:
            if task.name == task_name:
                found_task = task
                break

        self.current_tab.remove_task(found_task)
        self.save()

    def add_tab(self, tab_name: str):
        new_tab = tab_class.Tab(tab_name)
        self.tabs.append(new_tab)

        self.save()

    def get_tab(self, tab_name: str):
        for tab in self.tabs:
            if tab.name == tab_name:
                return tab

    def has_tab(self, tab_name: str):
        for data in self.tabs:
            if data.name == tab_name:
                return True

        return False

    def submit_data(self, data: dict):
        self.custom_load(data)
        self.save()


    def custom_load(self, data: dict):
        self.tabs = []
        self.current_data = data
        for tab_name, tab_data in data["tabs"].items():
            new_tab = tab_class.Tab(tab_name)
            new_tab.name = tab_name
            
            for task_name, task_data in tab_data.items():
                new_task = task_class.Task(task_name)
                new_task.description = task_data["description"]
                new_task.date_added = task_data["date_added"]
                new_task.urgent = task_data["urgent"]
            
                new_tab.add_task(new_task)
            
            self.tabs.append(new_tab)

    def load(self):
        self.tabs = []

        with open(self.current_data_path, "r") as f:
            data = json.load(f)

        self.current_data = data


        # print(data["tabs"])
        self.tabs = []
        for tab_name, tab_data in data["tabs"].items():
            new_tab = tab_class.Tab(tab_name)
            new_tab.name = tab_name

            for task_name, task_data in tab_data.items():
                new_task = task_class.Task(task_name)
                new_task.description = task_data["description"]
                new_task.date_added = task_data["date_added"]
                new_task.urgent = task_data["urgent"]

                new_tab.add_task(new_task)

            self.tabs.append(new_tab)

    def format_data(self):
        formated_tabs = {}
        for tab in self.tabs:
            formated_tabs[tab.name] = {}
            for task in tab.tasks:
                formated_tabs[tab.name][task.name] = {
                    "description": task.description,
                    "urgent": task.urgent,
                    "date_added": task.date_added
                }

        dat = {
            "tabs": formated_tabs
        }
        return dat
    
    def save(self):
        dat = self.format_data()
        print(dat)

        with open(self.current_data_path, "w") as f:

            json.dump(
                dat,
                f,
                indent=4
            )

    def get_data(self):
        return self.current_data