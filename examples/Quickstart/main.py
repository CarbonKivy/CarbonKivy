import os
import sys

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.resources import resource_add_path

sys.path.insert(0, os.path.dirname(__file__))
resource_add_path(os.path.dirname(__file__))

from carbonkivy.app import CarbonApp
from carbonkivy.uix.notification import CNotificationToast
from carbonkivy.uix.screen import CScreen
from carbonkivy.uix.screenmanager import CScreenManager


def set_softinput(*args) -> None:
    Window.keyboard_anim_args = {"d": 0.2, "t": "in_out_expo"}
    Window.softinput_mode = "below_target"


Window.on_restore(Clock.schedule_once(set_softinput, 0.1))

KV = """
<HomeScreen>:
    CStackLayout:
        CBoxLayout:
            orientation: "vertical"
            padding: dp(24)
            spacing: dp(32)
            adaptive: [False, True]

            CBoxLayout:
                adaptive: [False, True]
                spacing: dp(12)

                CLabel:
                    text: "Welcome to CarbonKivy"
                    style: "heading_04"
                    pos_hint: {"center_y": 0.5}

                CButtonGhost:
                    text: "Settings"
                    icon: "settings"
                    role: "Medium"
                    on_press:
                        root.manager.current = "settings"

            CDivider:

            CTextInputLayout:
                CTextInputLabel:
                    text: "Project Name"
                CTextInput:
                    id: project_input
                    hint_text: "e.g. Carbon Dashboard"
                CTextInputHelperText:
                    text: "Used as your workspace title"

            CButtonPrimary:
                text: "Create Workspace"
                icon: "add"
                role: "Large Productive"
                on_press:
                    app.notify_created(project_input.text)

<SettingsScreen>:
    CStackLayout:
        CBoxLayout:
            orientation: "vertical"
            padding: dp(24)
            spacing: dp(20)
            adaptive: [False, True]

            CBoxLayout:
                adaptive: [False, True]
                spacing: dp(12)

                CButtonGhost:
                    icon: "arrow--left"
                    spacing: 0
                    role: "Medium"
                    on_press:
                        root.manager.current = "home"

                CLabel:
                    text: "Appearance"
                    style: "heading_04"
                    pos_hint: {"center_y": 0.5}

            CDivider:

            CBoxLayout:
                adaptive: [False, True]
                padding: dp(16)
                spacing: dp(16)
                bg_color: app.layer_01

                CLabel:
                    text: "Dark Mode (Gray100)"
                    style: "body_02"
                    pos_hint: {"center_y": 0.5}

                CToggle:
                    active: app.theme == "Gray100"
                    pos_hint: {"center_y": 0.5}
                    on_toggle:
                        app.theme = "Gray100" if self.active else "White"
"""


class UI(CScreenManager):
    pass


class HomeScreen(CScreen):
    pass


class SettingsScreen(CScreen):
    pass


class MyApp(CarbonApp):
    def __init__(self, **kwargs) -> None:
        self.theme = "White"
        super().__init__(**kwargs)

    def build(self) -> UI:
        Builder.load_string(KV)
        sm = UI()
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(SettingsScreen(name="settings"))
        return sm

    def notify_created(self, name: str) -> None:
        label = name.strip() or "Untitled Workspace"
        CNotificationToast(
            title="Workspace Ready",
            subtitle=f"Created '{label}' successfully.",
            status="Success",
            time_caption_enabled=True,
        ).open()


if __name__ == "__main__":
    MyApp().run()
