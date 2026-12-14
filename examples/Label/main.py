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
        width: dp(460)
        padding: dp(28)
        spacing: dp(20)
        bg_color: app.layer_01
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CLabel:
            text: "IBM Plex Sans — Heading 04"
            style: "heading_04"
            typeface: "IBM Plex Sans"
            weight_style: "Medium"

        CLabel:
            text: "IBM Plex Serif — Body 02 Italic"
            style: "body_02"
            typeface: "IBM Plex Serif"
            weight_style: "Italic"
            color: app.text_secondary

        CLabel:
            text: "IBM Plex Mono — Code 02"
            style: "code_02"
            typeface: "IBM Plex Mono"
            weight_style: "Medium"

        CBoxLayout:
            adaptive: [True, True]
            spacing: dp(12)

            CLabelNeutralCircular:
                text: "ONLINE"
                style: "label_01"
                weight_style: "SemiBold"
                padding: [dp(12), dp(6)]
                bg_color: app.support_success
                color: app.text_on_color
                radius: [self.height / 2]

            CLabelNeutralCircular:
                text: "v0.0.6"
                style: "label_01"
                weight_style: "Medium"
                padding: [dp(12), dp(6)]
                bg_color: app.interactive
                color: app.text_on_color
                radius: [self.height / 2]
"""


class myapp(CarbonApp):
    def __init__(self, *args, **kwargs):
        super(myapp, self).__init__(*args, **kwargs)

    def build(self) -> CScreen:
        screen = Builder.load_string(appkv)
        return screen


if __name__ == "__main__":
    myapp().run()
