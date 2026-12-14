from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen

KV = """
<SelectableRow@FocusContainer>:
    adaptive: [False, True]
    padding: [dp(16), dp(12)]
    spacing: dp(12)
    bg_color: app.layer_01
    line_color_focus: app.focus
    label_text: ""

    CCheckbox:
        id: chk
        pos_hint: {"center_y": 0.5}

    CLabel:
        text: root.label_text
        pos_hint: {"center_y": 0.5}

CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        size_hint_x: None
        width: dp(360)
        spacing: dp(8)
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CLabel:
            text: "System Preferences"
            style: "heading_03"

        SelectableRow:
            label_text: "Enable automated backups"

        SelectableRow:
            label_text: "Sync across devices"

        SelectableRow:
            label_text: "Hardware acceleration"
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
