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
    pass
# application.save()

eel.init('web')
eel.start(
    'index.html',
    size=(800, 600),
    mode='edge'
)