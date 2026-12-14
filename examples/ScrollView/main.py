from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen

KV = """
CScreen:
    bg_color: app.background

    CScrollView:
        do_scroll_x: False

        CBoxLayout:
            orientation: "vertical"
            adaptive: [False, True]
            padding: dp(24)
            spacing: dp(16)

            CLabel:
                text: "ElasticScrollView & CScrollView"
                style: "heading_04"

            CLabel:
                text: "Drag past the top or bottom edge to see ElasticScrollEffect bounce physics."
                style: "body_01"
                color: app.text_secondary

            CBoxLayout:
                orientation: "vertical"
                adaptive: [False, True]
                padding: dp(16)
                spacing: dp(8)
                bg_color: app.layer_01
                CLabel:
                    text: "Card 1 — Layer 01"
                    style: "heading_02"
                CLabel:
                    text: "Scrollable item inside CScrollView."
                    style: "body_01"
                    color: app.text_secondary

            CBoxLayout:
                orientation: "vertical"
                adaptive: [False, True]
                padding: dp(16)
                spacing: dp(8)
                bg_color: app.layer_01
                CLabel:
                    text: "Card 2 — Layer 01"
                    style: "heading_02"
                CLabel:
                    text: "Scrollable item inside CScrollView."
                    style: "body_01"
                    color: app.text_secondary

            CBoxLayout:
                orientation: "vertical"
                adaptive: [False, True]
                padding: dp(16)
                spacing: dp(8)
                bg_color: app.layer_01
                CLabel:
                    text: "Card 3 — Layer 01"
                    style: "heading_02"
                CLabel:
                    text: "Scrollable item inside CScrollView."
                    style: "body_01"
                    color: app.text_secondary

            CBoxLayout:
                orientation: "vertical"
                adaptive: [False, True]
                padding: dp(16)
                spacing: dp(8)
                bg_color: app.layer_01
                CLabel:
                    text: "Card 4 — Layer 01"
                    style: "heading_02"
                CLabel:
                    text: "Scrollable item inside CScrollView."
                    style: "body_01"
                    color: app.text_secondary
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
