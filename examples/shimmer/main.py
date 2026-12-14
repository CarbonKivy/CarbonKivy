from kivy.lang import Builder
from kivy.uix.image import AsyncImage

from carbonkivy.app import CarbonApp
from carbonkivy.effects import ShimmerEffect
from carbonkivy.uix.screen import CScreen


class ShimmerImage(ShimmerEffect, AsyncImage):
    def on_load(self, *args) -> None:
        self.shimmering = False


KV = """
CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [True, True]
        padding: dp(32)
        spacing: dp(16)
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        ShimmerImage:
            id: hero_img
            source: ""
            shimmering: True
            shimmer_base_color: app.skeleton_background
            shimmer_shine_color: app.skeleton_element
            size_hint: None, None
            size: dp(320), dp(200)
            pos_hint: {"center_x": 0.5}

        CButtonPrimary:
            text: "Toggle Shimmer"
            pos_hint: {"center_x": 0.5}
            on_press:
                hero_img.shimmering = not hero_img.shimmering
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
