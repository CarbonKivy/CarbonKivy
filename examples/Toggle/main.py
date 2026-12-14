import os
import sys

from kivy.resources import resource_add_path

sys.path.insert(0, os.path.dirname(__file__))
resource_add_path(os.path.dirname(__file__))

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen


def set_softinput(*args) -> None:
    Window.keyboard_anim_args = {"d": 0.2, "t": "in_out_expo"}
    Window.softinput_mode = "below_target"


Window.on_restore(Clock.schedule_once(set_softinput, 0.1))

appkv = """
CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        size_hint_x: None
        width: dp(320)
        padding: dp(24)
        spacing: dp(20)
        bg_color: app.layer_01
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CBoxLayout:
            adaptive: [False, True]
            spacing: dp(16)

            CLabel:
                text: "Dark Theme (Gray100)"
                style: "body_02"
                pos_hint: {"center_y": 0.5}

            CToggle:
                role: "Large"
                active: app.theme == "Gray100"
                pos_hint: {"center_y": 0.5}
                on_toggle:
                    app.theme = "Gray100" if self.active else "White"

        CDivider:

        CBoxLayout:
            adaptive: [False, True]
            spacing: dp(16)

            CLabel:
                text: "Compact Alerts (Small)"
                style: "body_02"
                pos_hint: {"center_y": 0.5}

            CToggle:
                role: "Small"
                active: True
                pos_hint: {"center_y": 0.5}
                on_toggle:
                    print("Compact alerts:", self.active)
"""


class myapp(CarbonApp):
    def __init__(self, *args, **kwargs):
        super(myapp, self).__init__(*args, **kwargs)

    def build(self) -> CScreen:
        screen = Builder.load_string(appkv)
        return screen


if __name__ == "__main__":
    myapp().run()
