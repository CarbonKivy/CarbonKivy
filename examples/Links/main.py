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
        padding: dp(24)
        spacing: dp(24)
        adaptive: [True, True]
        bg_color: app.layer_01
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CLink:
            url: "https://github.com/CarbonKivy/CarbonKivy"
            external: True

            CLinkText:
                text: "Standalone Link"

            CLinkIcon:
                icon: "arrow--up-right"

        CLink:
            url: "https://github.com/CarbonKivy/CarbonKivy"
            external: True
            cstate: "visited"

            CLinkText:
                text: "Standalone Link Visited"

            CLinkIcon:
                icon: "arrow--up-right"

        CLink:
            url: "https://github.com/CarbonKivy/CarbonKivy"
            external: True
            cstate: "active"

            CLinkText:
                text: "Standalone Link Active"

            CLinkIcon:
                icon: "arrow--up-right"

        CLink:
            url: "https://github.com/CarbonKivy/CarbonKivy"
            external: True
            cstate: "disabled"

            CLinkText:
                text: "Standalone Link Disabled"

            CLinkIcon:
                icon: "arrow--up-right"

        CLink:
            url: "https://github.com/CarbonKivy/CarbonKivy"
            external: True
            role: "Medium"

            CLinkIcon:
                icon: "logo--github"
"""


class myapp(CarbonApp):
    def __init__(self, *args, **kwargs):
        super(myapp, self).__init__(*args, **kwargs)

    def build(self) -> CScreen:
        screen = Builder.load_string(appkv)
        return screen


if __name__ == "__main__":
    myapp().run()
