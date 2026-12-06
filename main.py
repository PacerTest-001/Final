import eel
from application.app import App

application = App()
application.run()

eel.init("web")
eel.start(
    "index.html",
    size=(800, 800),
    mode="edge",
)