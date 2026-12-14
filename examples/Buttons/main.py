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
    bg_color: app.background

    CBoxLayout:
        orientation: "vertical"
        adaptive: [True, True]
        spacing: dp(16)
        padding: dp(24)
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CBoxLayout:
            adaptive: [True, True]
            spacing: dp(16)

            CButtonPrimary:
                text: "Primary Button"
                role: "Large Productive"
                icon: "add--large"

            CButtonPrimary:
                icon: "add--large"
                role: "Large Productive"
                spacing: 0

        CBoxLayout:
            adaptive: [True, True]
            spacing: dp(16)

            CButtonSecondary:
                text: "Secondary Button"
                role: "Large Productive"
                icon: "add--large"

            CButtonSecondary:
                icon: "add--large"
                role: "Large Productive"
                spacing: 0

        CBoxLayout:
            adaptive: [True, True]
            spacing: dp(16)

            CButtonTertiary:
                text: "Tertiary Button"
                role: "Large Productive"
                icon: "add--large"

            CButtonTertiary:
                icon: "add--large"
                role: "Large Productive"
                spacing: 0

        CBoxLayout:
            adaptive: [True, True]
            spacing: dp(16)

            CButtonGhost:
                text: "Ghost Button"
                role: "Large Productive"
                icon: "add--large"

            CButtonGhost:
                icon: "add--large"
                role: "Large Productive"
                spacing: 0

        CBoxLayout:
            adaptive: [True, True]
            spacing: dp(16)

            CButtonDanger:
                text: "Danger Button"
                role: "Large Productive"
                icon: "add--large"

            CButtonDanger:
                icon: "add--large"
                role: "Large Productive"
                spacing: 0

        CBoxLayout:
            adaptive: [True, True]
            spacing: dp(16)

            CButtonCircular:
                text: "Go Online"
                icon: "connection-signal"
                role: "Large Productive"
                radius: self.height / 2
                bg_color: app.support_success
                active_color: app.button_primary_active
                text_color: app.text_on_color

            CButtonCircular:
                icon: "settings"
                role: "Large Productive"
                spacing: 0
                radius: self.height / 2
                bg_color: app.layer_01
                text_color: app.icon_primary
                text_color_focus: app.icon_primary
                text_color_hover: app.icon_primary
"""


class myapp(CarbonApp):
    def __init__(self, *args, **kwargs):
        self.theme = "Gray100"
        super(myapp, self).__init__(*args, **kwargs)

    def build(self, *args) -> CScreen:
        screen = Builder.load_string(appkv)
        return screen


if __name__ == "__main__":
    myapp().run()
