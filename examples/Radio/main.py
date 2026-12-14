import os
import sys

from kivy.resources import resource_add_path

sys.path.insert(0, os.path.dirname(__file__))
resource_add_path(os.path.dirname(__file__))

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
CScreen:

    CRadioGroupLayout:
        pos_hint: {"center_x": 0.5, "center_y": 0.5}

        CRadioGroupLabel:
            text: "Deployment region"

        CRadioGroupHelperText:
            text: "Select one primary region"

        CRadioGroup:
            id: group_master
            pos_hint: {"center_x": 0.5, "center_y": 0.5}
            size_hint_x: None
            width: dp(256)

            CRadioItem:

                CRadioButton:
                    pos_hint: {"center_y": 0.5}
                    group_master: group_master
                    default: True

                CRadioButtonLabel:
                    text: "us-east"
                    pos_hint: {"center_y": 0.5}

            CRadioItem:

                CRadioButton:
                    pos_hint: {"center_y": 0.5}
                    group_master: group_master

                CRadioButtonLabel:
                    text: "eu-central"
                    pos_hint: {"center_y": 0.5}

            CRadioItem:

                CRadioButton:
                    pos_hint: {"center_y": 0.5}
                    group_master: group_master

                CRadioButtonLabel:
                    text: "ap-south"
                    pos_hint: {"center_y": 0.5}
"""


class myapp(CarbonApp):
    def __init__(self, *args, **kwargs):
        super(myapp, self).__init__(*args, **kwargs)

    def build(self) -> CScreen:
        screen = Builder.load_string(appkv)
        return screen


if __name__ == "__main__":
    myapp().run()
