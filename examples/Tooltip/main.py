from kivy.clock import Clock
from kivy.core.window import Window
from kivy.input.providers.mouse import MouseMotionEvent
from kivy.lang import Builder
from kivy.metrics import dp

from carbonkivy.app import CarbonApp
from carbonkivy.behaviors import ElevationBehavior, TooltipBehavior
from carbonkivy.uix.button import CButtonPrimary
from carbonkivy.uix.screen import CScreen
from carbonkivy.uix.tooltip import CTooltip


def set_softinput(*args) -> None:
    Window.keyboard_anim_args = {"d": 0.2, "t": "in_out_expo"}
    Window.softinput_mode = "below_target"


Window.on_restore(Clock.schedule_once(set_softinput, 0.1))

appkv = """
CScreen:
    CLabel:
        text: "Hover or drag the button around the window to see automatic tooltip edge flipping."
        style: "body_01"
        color: app.text_secondary
        halign: "center"
        pos_hint: {"center_x": 0.5, "top": 0.92}

    TooltipButton:
        text: "Hover / Drag Me"
        icon: "information"
        pos_hint: {"center_x": 0.5, "center_y": 0.5}
"""


class TooltipButton(CButtonPrimary, ElevationBehavior, TooltipBehavior):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.tooltip = CTooltip(
            text="This is a contextual Tooltip that flips direction near window edges.",
            width=dp(260),
            margin=dp(8),
        )

    def on_touch_down(self, touch: MouseMotionEvent) -> bool | None:
        if self.collide_point(*touch.pos):
            touch.grab(self)
        return super().on_touch_down(touch)

    def on_touch_move(self, touch: MouseMotionEvent, *args) -> bool | None:
        if touch.grab_current is self:
            self.pos_hint = {}
            self.center = touch.pos
            return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch: MouseMotionEvent) -> bool | None:
        if touch.grab_current is self:
            touch.ungrab(self)
        return super().on_touch_up(touch)


class myapp(CarbonApp):
    def __init__(self, *args, **kwargs):
        super(myapp, self).__init__(*args, **kwargs)

    def build(self) -> CScreen:
        screen = Builder.load_string(appkv)
        return screen


if __name__ == "__main__":
    myapp().run()
