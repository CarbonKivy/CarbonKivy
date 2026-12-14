from kivy.core.window import Window
from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen
from carbonkivy.utils import update_system_ui

KV = """
CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [True, True]
        padding: dp(24)
        spacing: dp(16)
        bg_color: app.layer_01
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CLabelNeutral:
            text: f"Edge-to-Edge Theme: {app.theme}"
            style: "heading_03"

        CButtonPrimary:
            text: "Toggle Theme"
            icon: "contrast"
            pos_hint: {"center_x": 0.5}
            on_press:
                app.theme = "Gray100" if app.theme == "White" else "White"
"""


class MobileApp(CarbonApp):
    def __init__(self, **kwargs) -> None:
        self.defaults = False
        super().__init__(**kwargs)

    def on_theme(self, *args) -> None:
        super().on_theme(*args)
        self.apply_styles()

    def apply_styles(self) -> None:
        Window.clearcolor = self.background
        icon_style = "Dark" if self.theme in ("White", "Gray10") else "Light"
        update_system_ui(
            self.background,
            self.background,
            icon_style=icon_style,
            pad_nav=True,
        )

    def build(self) -> CScreen:
        self.apply_styles()
        return Builder.load_string(KV)


if __name__ == "__main__":
    MobileApp().run()
