from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen
from carbonkivy.uix.screenmanager import CScreenManager

KV = """
<HomeScreen>:
    CButtonPrimary:
        text: "Go to Details"
        icon: "arrow--right"
        pos_hint: {"center_x": 0.5, "center_y": 0.5}
        on_press: root.manager.current = "details"

<DetailsScreen>:
    CButtonSecondary:
        text: "Back Home"
        icon: "arrow--left"
        pos_hint: {"center_x": 0.5, "center_y": 0.5}
        on_press: root.manager.current = "home"
"""


class HomeScreen(CScreen):
    pass


class DetailsScreen(CScreen):
    pass


class MyApp(CarbonApp):
    def build(self) -> CScreenManager:
        Builder.load_string(KV)
        sm = CScreenManager()
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(DetailsScreen(name="details"))
        return sm


if __name__ == "__main__":
    MyApp().run()
