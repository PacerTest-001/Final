import eel
from web.application import app

application = app.App()
application.run()

@eel.expose
def add_tab(tab_name: str):
    application.add_tab(tab_name)

@eel.expose
def get_tabs():
    return application.get_data()

@eel.expose
def set_tab(tab_name: str):
    application.inspect_tab(tab_name)

@eel.expose
def add_task(task_name: str):
    application.add_task(task_name)

@eel.expose
def delete_task(task_name: str):
    print("HERE!")
    application.remove_task(task_name)

@eel.expose
def send_data(data: dict):
    # print(type(data))
    print("DATA\n\n")
    print(data)
    application.submit_data(data)

@eel.expose
def is_focus():
    # print(tab)
    # print(application.current_tab.name + "<-")
    # print(application.current_tab.name.__eq__(tab))
    return application.current_tab.name

# application.save()

eel.init('web')
eel.start(
    'index.html',
    size=(800, 600),
    mode='edge'
)