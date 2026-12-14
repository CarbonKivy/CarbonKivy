from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen

KV = """
CScreen:
    bg_color: app.background

    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        size_hint_x: None
        width: dp(460)
        padding: dp(24)
        spacing: dp(28)
        bg_color: app.layer_01
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CLabel:
            text: "Layer 01 Card"
            style: "heading_03"

        CTextInputLayout:
            CTextInputLabel:
                text: "Layer 01 Input"
            CTextInput:
                hint_text: "Uses app.field_01"

        CBoxLayout:
            orientation: "vertical"
            adaptive: [False, True]
            padding: dp(16)
            spacing: dp(26)
            bg_color: app.layer_02

            CLabel:
                text: "Nested Layer 02 Panel"
                style: "heading_02"

            CTextInputLayout:
                CTextInputLabel:
                    text: "Nested Input"
                CTextInput:
                    hint_text: "Automatically styled for the active layer"
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
