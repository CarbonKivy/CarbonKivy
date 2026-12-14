from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.effects import GradientEffect
from carbonkivy.uix.boxlayout import CBoxLayout
from carbonkivy.uix.screen import CScreen


class GradientLayout(GradientEffect, CBoxLayout):
    pass


KV = """
CScreen:
    CStackLayout:
        padding: dp(24)
        spacing: dp(24)
        size_hint: 1, 1

        GradientLayout:
            orientation: "vertical"
            padding: dp(24)
            gradient_type: "linear"
            gradient_color_top: app.blue_80
            gradient_color_bottom: app.blue_50
            gradient_animated: True
            gradient_wave_height: 0.06
            gradient_wave_count: 3.5
            size_hint: 1, 0.5

            CLabelNeutral:
                text: "Animated Linear Wave Gradient"
                style: "heading_04"
                color: app.text_on_color

        GradientLayout:
            orientation: "vertical"
            padding: dp(24)
            gradient_type: "radial"
            gradient_color_top: app.gray_100
            gradient_color_bottom: app.teal_50
            gradient_radial_center: [0.25, 0.7]
            gradient_radial_radius: 0.85
            gradient_animated: True
            size_hint: 1, 0.5

            CLabelNeutral:
                text: "Animated Radial Gradient"
                style: "heading_04"
                color: app.text_on_color
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
