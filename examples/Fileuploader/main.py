import os
import sys

from kivy.resources import resource_add_path

sys.path.append(os.path.dirname(__file__))
resource_add_path(os.path.dirname(__file__))

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.properties import StringProperty


def set_softinput(*args) -> None:
    Window.keyboard_anim_args = {"d": 0.2, "t": "in_out_expo"}
    Window.softinput_mode = "below_target"


Window.on_restore(Clock.schedule_once(set_softinput, 0.1))

from carbonkivy.app import CarbonApp
from carbonkivy.uix.fileuploader import CFileUploader
from carbonkivy.uix.screen import CScreen
from carbonkivy.uix.screenmanager import CScreenManager


class UI(CScreenManager):
    pass


class HomeScreen(CScreen):
    pass


class myapp(CarbonApp):
    selected_summary = StringProperty("No file selected")
    preview_source = StringProperty("")

    def __init__(self, *args, **kwargs):
        super(myapp, self).__init__(*args, **kwargs)
        self.load_all_kv_files(self.directory)
        self.file_uploader = CFileUploader()
        self.file_uploader.bind(file=self.select_file)
        self.file_uploader.bind(files=self.select_files)
        self.file_uploader.filters = {
            "All Images": ["*.jpg", "*.jpeg", "*.png"],
            "JPEG Files": ["*.jpg", "*.jpeg"],
            "PNG Files": ["*.png"],
        }

    def select_file(self, instance, value):
        if value:
            self.selected_summary = os.path.basename(value)
            self.preview_source = value

    def select_files(self, instance, values):
        if values:
            names = ", ".join(os.path.basename(p) for p in values)
            self.selected_summary = f"{len(values)} file(s): {names}"
            self.preview_source = values[0]

    def build(self) -> CScreenManager:
        self.manager_screens = CScreenManager()
        self.manager_screens.add_widget(HomeScreen(name="home"))
        return self.manager_screens


if __name__ == "__main__":
    app = myapp()
    app.run()
