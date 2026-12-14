from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout

from carbonkivy.app import CarbonApp
from carbonkivy.behaviors import (
    AdaptiveBehavior,
    BackgroundColorBehaviorCircular,
    BackgroundColorBehaviorRectangular,
    DeclarativeBehavior,
    ElevationBehavior,
    HoverBehavior,
)
from carbonkivy.uix.screen import CScreen


class RoundedCard(
    AdaptiveBehavior,
    BackgroundColorBehaviorCircular,
    BoxLayout,
    DeclarativeBehavior,
):
    pass


class ElevatedCard(
    AdaptiveBehavior,
    BackgroundColorBehaviorCircular,
    ElevationBehavior,
    BoxLayout,
    DeclarativeBehavior,
):
    pass


class HoverCard(
    AdaptiveBehavior,
    BackgroundColorBehaviorRectangular,
    HoverBehavior,
    BoxLayout,
    DeclarativeBehavior,
):
    pass


KV = """
CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        size_hint_x: None
        width: dp(400)
        spacing: dp(24)
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        RoundedCard:
            orientation: "vertical"
            adaptive: [False, True]
            padding: dp(16)
            spacing: dp(4)
            radius: dp(16)
            bg_color: app.layer_01
            line_color: app.border_subtle_01
            line_width: dp(1)

            CLabel:
                text: "BackgroundColorBehaviorCircular"
                style: "heading_02"
            CLabel:
                text: "Rounded corners with subtle border."
                style: "body_01"
                color: app.text_secondary

        ElevatedCard:
            orientation: "vertical"
            adaptive: [False, True]
            padding: dp(16)
            spacing: dp(4)
            bg_color: app.layer_01
            radius: dp(12)
            shadow_color: [0, 0, 0, 0.2]
            shadow_blur_radius: dp(16)
            shadow_offset: [0, dp(-4)]
            shadow_border_radius: self.radius

            CLabel:
                text: "ElevationBehavior"
                style: "heading_02"
            CLabel:
                text: "Configurable BoxShadow elevation."
                style: "body_01"
                color: app.text_secondary

        HoverCard:
            orientation: "vertical"
            adaptive: [False, True]
            padding: dp(16)
            spacing: dp(4)
            bg_color: app.layer_01
            hover_color: app.layer_hover_01

            CLabel:
                text: "HoverBehavior"
                style: "heading_02"
            CLabel:
                text: "Move your mouse over this card on desktop."
                style: "body_01"
                color: app.text_secondary
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
