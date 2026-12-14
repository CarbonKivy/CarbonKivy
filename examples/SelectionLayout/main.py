from kivy.lang import Builder
from kivy.properties import StringProperty

from carbonkivy.app import CarbonApp
from carbonkivy.behaviors import SelectableBehavior
from carbonkivy.uix.focuscontainer import FocusContainer
from carbonkivy.uix.screen import CScreen


class OptionRow(FocusContainer, SelectableBehavior):
    text = StringProperty()

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self.selected = not self.selected
        return super().on_touch_down(touch)


KV = """
<OptionRow>:
    adaptive: [False, True]
    padding: [dp(16), dp(12)]
    spacing: dp(12)
    bg_color: app.layer_selected_01 if self.selected else app.layer_01

    canvas.after:
        Color:
            rgba: app.border_interactive if self.selected else app.transparent
        Line:
            width: dp(2)
            points: [self.x + dp(1), self.y + dp(2), self.x + dp(1), self.top - dp(2)]

    CCheckbox:
        active: root.selected
        pos_hint: {"center_y": 0.5}

    CLabel:
        text: root.text
        pos_hint: {"center_y": 0.5}

CScreen:
    CBoxLayout:
        orientation: "vertical"
        adaptive: [False, True]
        size_hint_x: None
        width: dp(380)
        padding: dp(24)
        spacing: dp(16)
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CLabel:
            text: f"Selected count: {len(sel_layout.selected_items)}"
            style: "heading_03"

        CSelectionLayout:
            id: sel_layout
            selection_type: "Multiple"
            spacing: dp(4)

            OptionRow:
                text: "Standard Tier"
                default: True
            OptionRow:
                text: "Priority Support"
            OptionRow:
                text: "Dedicated SLA"
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
