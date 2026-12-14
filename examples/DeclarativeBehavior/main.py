from kivy.metrics import dp

from carbonkivy.app import CarbonApp
from carbonkivy.uix.boxlayout import CBoxLayout
from carbonkivy.uix.button import CButtonPrimary
from carbonkivy.uix.label import CLabel
from carbonkivy.uix.screen import CScreen


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        screen = CScreen(
            CBoxLayout(
                CLabel(
                    id="title_lbl",
                    text="Built in Declarative Python",
                    style="heading_04",
                    halign="center",
                ),
                CButtonPrimary(
                    text="Update Title",
                    icon="edit",
                    role="Large Productive",
                    pos_hint={"center_x": 0.5},
                    on_press=lambda *_: setattr(
                        self.root.get_ids().title_lbl, "text", "Updated!"
                    ),
                ),
                id="container",
                orientation="vertical",
                adaptive=[False, True],
                padding=dp(24),
                spacing=dp(16),
                pos_hint={"center_x": 0.5, "center_y": 0.5},
            )
        )
        return screen


if __name__ == "__main__":
    MyApp().run()
