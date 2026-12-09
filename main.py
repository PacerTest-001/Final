"""
Hello this is the final project.

What I made: I madea user task organizer where you can write
and add tabs/tasks to the gui.

Made by Keith Lyles
"""

# Eel is what I am using for the GUI and the application is my app class.
import eel
from web.application import app

# Start up the App.
application = app.App()
application.run()

# @eel.expose is the way I can use python functions in side of javascript.
# So that is why you see @eel.expose on these functions.
# Most of which just get directed to the application.

# Adds a tab from the application.
@eel.expose
def add_tab(tab_name: str):
    application.add_tab(tab_name)

# get all the data. (I should have named it just get data but...)
@eel.expose
def get_tabs():
    return application.get_data()

# This is for looking at other tabs.
@eel.expose
def set_tab(tab_name: str):
    application.inspect_tab(tab_name)

# Adds a task.
@eel.expose
def add_task(task_name: str):
    application.add_task(task_name)

# There was a problem with the delete task soooo.
# @eel.expose
# def delete_task(task_name: str):
#     print("HERE!")
#     application.remove_task(task_name)

# This allows the json to just send raw data and change the json based off of it.
@eel.expose
def send_data(data: dict):
    # print(type(data))
    print("DATA\n\n")
    print(data)
    application.submit_data(data)

# This is to see which tab the user is using currently.
@eel.expose
def is_focus():
    # print(tab)
    # print(application.current_tab.name + "<-")
    # print(application.current_tab.name.__eq__(tab))
    return application.current_tab.name

# application.save()

# init is just saying where all the files are.
eel.init('web')

# This is where I have to state the html and start size.
# Start acually runs the GUI. (As you can see, mode can be changed to chrome
# but the computer would need to have chromium installed.)
eel.start(
    'index.html',
    size=(800, 600),
    mode='edge'
)