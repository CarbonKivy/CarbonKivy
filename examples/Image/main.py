import os
import sys

from kivy.lang import Builder
from kivy.resources import resource_add_path

sys.path.insert(0, os.path.dirname(__file__))
resource_add_path(os.path.dirname(__file__))

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen

KV = """
CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        size_hint_x: None
        width: dp(320)
        bg_color: app.layer_01
        padding: dp(16)
        spacing: dp(12)
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CImage:
            source: "product.jpg"
            ratio: [16, 9]
            fit_mode: "cover"

        CLabel:
            text: "16:9 Responsive Image"
            style: "heading_02"

        CLabel:
            text: "CImage preserves its aspect ratio automatically when size_hint_y is None."
            style: "body_01"
            color: app.text_secondary
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
