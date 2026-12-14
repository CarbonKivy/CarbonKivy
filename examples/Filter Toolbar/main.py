from datetime import date

from kivy.lang import Builder
from kivy.properties import ObjectProperty, StringProperty
from kivy.uix.behaviors import ButtonBehavior

from carbonkivy.app import CarbonApp
from carbonkivy.behaviors import SelectableBehavior, SelectionBehavior
from carbonkivy.uix.anchorlayout import CAnchorLayout
from carbonkivy.uix.boxlayout import CBoxLayout
from carbonkivy.uix.datepicker import CDatePicker
from carbonkivy.uix.dropdown import CDropdown
from carbonkivy.uix.screen import CScreen


class FilterRoleOption(ButtonBehavior, CBoxLayout, SelectableBehavior):
    text = StringProperty()


class RoleFilterDropdown(SelectionBehavior, CDropdown):
    selected_role = StringProperty("All Roles")

    def on_selected_items(self, *args) -> None:
        for item in self.selected_items:
            self.selected_role = item.text
        self.visibility = False


class FilterToolbar(CAnchorLayout):
    start_date = StringProperty(date.today().strftime("%Y-%m-%d"))
    end_date = StringProperty(date.today().strftime("%Y-%m-%d"))
    start_picker = ObjectProperty()
    end_picker = ObjectProperty()
    role_dropdown = ObjectProperty()

    def __init__(self, **kwargs) -> None:
        self.start_picker = CDatePicker()
        self.end_picker = CDatePicker()
        self.start_picker.bind(selected_date=self._on_start_date)
        self.end_picker.bind(selected_date=self._on_end_date)
        super().__init__(**kwargs)

    def on_kv_post(self, base_widget) -> None:
        self.start_picker.master = self.ids.start_btn
        self.end_picker.master = self.ids.end_btn
        self.role_dropdown = RoleFilterDropdown(master=self.ids.role_btn)
        return super().on_kv_post(base_widget)

    def _on_start_date(self, instance, value) -> None:
        if value:
            self.start_date = value.strftime("%Y-%m-%d")
            self.start_picker.visibility = False

    def _on_end_date(self, instance, value) -> None:
        if value:
            self.end_date = value.strftime("%Y-%m-%d")
            self.end_picker.visibility = False


KV = """
<FilterRoleOption>:
    adaptive: [False, True]
    padding: [dp(16), dp(12)]
    bg_color: app.layer_selected_01 if self.selected else app.transparent
    on_press: self.selected = True

    CLabel:
        text: root.text
        pos_hint: {"center_y": 0.5}

<RoleFilterDropdown>:
    width: dp(180)
    padding: dp(4)
    shadow_color: [0, 0, 0, 0.2]
    shadow_blur_radius: dp(8)

    FilterRoleOption:
        text: "All Roles"
        default: True
    FilterRoleOption:
        text: "Drivers"
    FilterRoleOption:
        text: "Admins"

<FilterToolbar>:
    size_hint: 1, None
    height: toolbar_row.height
    bg_color: app.layer_01
    padding: dp(12)

    CBoxLayout:
        id: toolbar_row
        adaptive: [False, True]
        spacing: dp(6)

        CButtonGhost:
            id: start_btn
            text: f"From: {root.start_date}"
            icon: "calendar"
            role: "Small"
            padding: [dp(10), 0, dp(10), 0]
            on_press: root.start_picker.visibility = True

        CDivider:
            orientation: "vertical"

        CButtonGhost:
            id: end_btn
            text: f"To: {root.end_date}"
            icon: "calendar"
            role: "Small"
            padding: [dp(10), 0, dp(10), 0]
            on_press: root.end_picker.visibility = True

        CDivider:
            orientation: "vertical"

        CButtonGhost:
            id: role_btn
            text: root.role_dropdown.selected_role if root.role_dropdown else "All Roles"
            icon: "list--dropdown"
            role: "Small"
            padding: [dp(10), 0, dp(10), 0]
            on_press: root.role_dropdown.visibility = True

        CDivider:
            orientation: "vertical"

        CTextInputLayout:
            size_hint_x: 1
            CTextInput:
                hint_text: "Filter logs..."
                multiline: False

CScreen:
    bg_color: app.background

    CBoxLayout:
        orientation: "vertical"
        padding: dp(24)
        spacing: dp(20)

        CLabel:
            text: "Analytics & Logs"
            style: "heading_04"
            adaptive: [False, True]

        FilterToolbar:

        Widget:
"""


class MyApp(CarbonApp):
    def build(self) -> CScreen:
        return Builder.load_string(KV)


if __name__ == "__main__":
    MyApp().run()
