from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen

KV = """
CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        size_hint_x: None
        width: dp(400)
        padding: dp(24)
        spacing: dp(16)
        bg_color: app.layer_01
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CLabel:
            text: f"Current Theme: {app.theme}"
            style: "heading_04"

        CLabel:
            text: "Switch between Carbon's four standard themes at runtime."
            style: "body_01"
            color: app.text_secondary

        CBoxLayout:
            adaptive: [False, True]
            spacing: dp(16)
            padding: [0, dp(8)]

            CLabelNeutral:
                text: "Quick Dark Mode"
                style: "body_02"
                pos_hint: {"center_y": 0.5}

            CToggle:
                active: app.theme in ("Gray90", "Gray100")
                pos_hint: {"center_y": 0.5}
                on_toggle:
                    app.theme = "Gray100" if self.active else "White"

        CDivider:

        CGridLayout:
            cols: 2
            adaptive: [False, True]
            spacing: dp(8)

            CButtonPrimary:
                text: "White"
                size_hint_x: 1
                on_press: app.theme = "White"

            CButtonSecondary:
                text: "Gray10"
                size_hint_x: 1
                on_press: app.theme = "Gray10"

            CButtonTertiary:
                text: "Gray90"
                size_hint_x: 1
                on_press: app.theme = "Gray90"

            CButtonDanger:
                text: "Gray100"
                size_hint_x: 1
                on_press: app.theme = "Gray100"
"""


class MyApp(CarbonApp):
    def __init__(self, **kwargs) -> None:
        self.theme = "White"
        super().__init__(**kwargs)

    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
