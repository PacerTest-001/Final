import eel
from web.application import app

application = app.App()
application.run()

@eel.expose
def add_tab(tab_name: str):
    pass

@eel.expose
def get_tabs():
    return application.get_data()

application.save()

eel.init('web')
eel.start(
    'index.html',
    size=(800, 600),
    mode='edge'
)