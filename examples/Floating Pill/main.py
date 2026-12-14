from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout

from carbonkivy.app import CarbonApp
from carbonkivy.behaviors import (
    AdaptiveBehavior,
    BackgroundColorBehaviorCircular,
    DeclarativeBehavior,
    ElevationBehavior,
)
from carbonkivy.uix.screen import CScreen
from carbonkivy.uix.screenmanager import CScreenManager


def set_softinput(*args) -> None:
    Window.keyboard_anim_args = {"d": 0.2, "t": "in_out_expo"}
    Window.softinput_mode = "below_target"


Window.on_restore(Clock.schedule_once(set_softinput, 0.1))


class RoundedBoxLayout(
    AdaptiveBehavior,
    BackgroundColorBehaviorCircular,
    ElevationBehavior,
    BoxLayout,
    DeclarativeBehavior,
):
    pass


class UI(CScreenManager):
    pass


KV = """
<FloatingToolbar@RoundedBoxLayout>:
    orientation: "horizontal"
    adaptive: [True, True]
    padding: [dp(16), dp(8)]
    spacing: dp(12)
    radius: self.height / 2
    bg_color: app.layer_01
    shadow_color: [0, 0, 0, 0.18]
    shadow_blur_radius: dp(12)
    shadow_border_radius: self.radius
    pos_hint: {"center_x": 0.5}
    manager_screens: None

    CButtonCircular:
        icon: "home"
        role: "Medium"
        radius: self.height / 2
        bg_color: app.transparent
        text_color: app.icon_primary
        text_color_hover: app.icon_primary
        text_color_focus: app.icon_primary
        on_press:
            root.manager_screens.current = "home"

    CButtonCircular:
        icon: "email"
        role: "Medium"
        radius: self.height / 2
        bg_color: app.transparent
        text_color: app.icon_primary
        text_color_hover: app.icon_primary
        text_color_focus: app.icon_primary
        on_press:
            root.manager_screens.current = "mail"

    CButtonCircular:
        icon: "user--profile"
        role: "Medium"
        radius: self.height / 2
        bg_color: app.transparent
        text_color: app.icon_primary
        text_color_hover: app.icon_primary
        text_color_focus: app.icon_primary
        on_press:
            root.manager_screens.current = "profile"

    CButtonCircular:
        icon: "notification"
        role: "Medium"
        radius: self.height / 2
        bg_color: app.transparent
        text_color: app.icon_primary
        text_color_hover: app.icon_primary
        text_color_focus: app.icon_primary
        on_press:
            root.manager_screens.current = "notification"

    CButtonCircular:
        icon: "settings"
        role: "Medium"
        radius: self.height / 2
        bg_color: app.transparent
        text_color: app.icon_primary
        text_color_hover: app.icon_primary
        text_color_focus: app.icon_primary
        on_press:
            root.manager_screens.current = "settings"

CScreen:
    UI:
        id: manager_screens

        CScreen:
            name: "home"
            CLabelNeutral:
                text: "Home"
                style: "heading_07"
                pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CScreen:
            name: "mail"
            CLabelNeutral:
                text: "E-mails"
                style: "heading_07"
                pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CScreen:
            name: "profile"
            CLabelNeutral:
                text: "Profile"
                style: "heading_07"
                pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CScreen:
            name: "notification"
            CLabelNeutral:
                text: "Notifications"
                style: "heading_07"
                pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CScreen:
            name: "settings"
            CLabelNeutral:
                text: "Settings"
                style: "heading_07"
                pos_hint: {"center_x": 0.5, "center_y": 0.5}

    FloatingToolbar:
        pos: self.pos[0], dp(32)
        manager_screens: manager_screens
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
