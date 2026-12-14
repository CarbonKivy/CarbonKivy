from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout

from carbonkivy.app import CarbonApp
from carbonkivy.effects import FrostedGlassEffect
from carbonkivy.uix.screen import CScreen


class FrostedGlass(BoxLayout, FrostedGlassEffect):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)


KV = """
CScreen:
    CFloatLayout:
        CBoxLayout:
            id: backdrop
            orientation: "vertical"
            padding: dp(32)
            spacing: dp(16)
            bg_color: app.background

            Widget:

            CBoxLayout:
                adaptive: [True, True]
                spacing: dp(16)

                CBoxLayout:
                    size_hint: None, None
                    size: dp(140), dp(140)
                    bg_color: app.blue_60

                CBoxLayout:
                    size_hint: None, None
                    size: dp(140), dp(140)
                    bg_color: app.teal_50

                CBoxLayout:
                    size_hint: None, None
                    size: dp(140), dp(140)
                    bg_color: app.purple_60

            CLabel:
                text: "CarbonKivy Glassmorphism"
                style: "heading_06"
                color: app.interactive
                adaptive: [False, True]

            CLabel:
                text: "Content behind FrostedGlassEffect is captured via FBO and blurred in real time using a golden-angle spiral shader."
                style: "body_02"
                adaptive: [False, True]

        FrostedGlass:
            background: backdrop
            size_hint: None, None
            size: dp(380), dp(150)
            pos_hint: {"center_x": 0.5, "center_y": 0.32}
            padding: dp(20)
            blur_size: 0.04
            saturation: 1.6
            overlay_color: [0.06, 0.38, 1.0, 0.22]
            border_radius: [dp(16), dp(16), dp(16), dp(16)]
            outline_color: [1, 1, 1, 0.45]

            CLabel:
                text: "Floating Frosted Panel"
                style: "heading_03"
                color: app.text_on_color
                pos_hint: {"center_y": 0.5}
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
