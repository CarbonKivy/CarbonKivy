from carbonkivy.app import CarbonApp
from carbonkivy.devtools import LiveApp
from carbonkivy.uix.screenmanager import CScreenManager


class UI(CScreenManager):
    pass


class myapp(CarbonApp, LiveApp):
    def __init__(self, *args, **kwargs) -> None:
        super(myapp, self).__init__(*args, **kwargs)

    def build_app(self) -> UI:
        self.manager_screens = UI()
        return self.manager_screens


if __name__ == "__main__":
    app = myapp()
    app.run()
