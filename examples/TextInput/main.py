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
        spacing: dp(56)
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CTextInputLayout:
            CTextInputLabel:
                text: "Password"
            CTextInput:
                id: pwd
                hint_text: "Enter password"
                password: True
                multiline: False
            CTextInputHelperText:
                text: "Click the eye icon to toggle visibility"
            CTextInputTrailingIconButton:
                icon: "view" if pwd.password else "view--off"
                spacing: 0
                on_press:
                    pwd.password = not pwd.password

        CTextInputLayoutCircular:
            radius: self.height / 2
            CTextInputLabel:
                text: "Quick Search"
            CTextInput:
                hint_text: "Search items..."
                baseline_color: app.transparent
                multiline: False
            CTextInputTrailingIconButton:
                icon: "search"
                spacing: 0
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(appkv)


if __name__ == "__main__":
    MyApp().run()
