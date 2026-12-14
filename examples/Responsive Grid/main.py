from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder

from carbonkivy.app import CarbonApp
from carbonkivy.uix.screen import CScreen


def set_softinput(*args) -> None:
    Window.keyboard_anim_args = {"d": 0.2, "t": "in_out_expo"}
    Window.softinput_mode = "below_target"


Window.on_restore(Clock.schedule_once(set_softinput, 0.1))

appkv = """
<MetricCard@CBoxLayout>:
    orientation: "vertical"
    size_hint: 1, None
    height: dp(160)
    padding: dp(20)
    spacing: dp(8)
    bg_color: app.layer_01
    title: ""
    value: ""
    subtitle: ""

    CLabel:
        text: root.title
        style: "label_01"
        color: app.text_secondary

    CLabel:
        text: root.value
        style: "heading_05"

    CLabel:
        text: root.subtitle
        style: "helper_text_01"
        color: app.support_success

CScreen:
    CScrollView:
        do_scroll_x: False

        CGridLayout:
            responsive: True
            min_cols: 1
            cols: 2
            max_cols: 4
            scale_width: dp(240)
            adaptive: [False, True]
            padding: dp(24)
            spacing: dp(16)

            MetricCard:
                title: "ACTIVE USERS"
                value: "12,480"
                subtitle: "+8.4% vs last week"

            MetricCard:
                title: "API LATENCY"
                value: "18 ms"
                subtitle: "99.98% uptime"

            MetricCard:
                title: "DEPLOYMENTS"
                value: "142"
                subtitle: "All regions healthy"

            MetricCard:
                title: "CONVERSION"
                value: "4.6%"
                subtitle: "+0.7% this month"
"""


class myapp(CarbonApp):
    def __init__(self, *args, **kwargs):
        super(myapp, self).__init__(*args, **kwargs)

    def build(self) -> CScreen:
        screen = Builder.load_string(appkv)
        return screen


if __name__ == "__main__":
    myapp().run()
