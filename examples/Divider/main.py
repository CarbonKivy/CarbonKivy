from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen

KV = """
CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        size_hint_x: None
        width: dp(360)
        padding: dp(16)
        spacing: dp(16)
        bg_color: app.layer_01
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CLabel:
            text: "Account Settings"
            style: "heading_03"

        CDivider:

        CBoxLayout:
            adaptive: [False, True]
            spacing: dp(16)

            CButtonGhost:
                text: "Profile"

            CDivider:
                orientation: "vertical"

            CButtonGhost:
                text: "Security"
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
