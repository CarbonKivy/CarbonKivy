from kivy.lang import Builder
from kivy.properties import ObjectProperty, StringProperty
from kivy.uix.behaviors import ButtonBehavior

from carbonkivy.app import CarbonApp
from carbonkivy.behaviors import SelectableBehavior, SelectionBehavior
from carbonkivy.uix.boxlayout import CBoxLayout
from carbonkivy.uix.dropdown import CDropdown
from carbonkivy.uix.screen import CScreen


class EngineOption(ButtonBehavior, CBoxLayout, SelectableBehavior):
    title = StringProperty()


class EngineDropdown(SelectionBehavior, CDropdown):
    engine = StringProperty("Google")

    def on_selected_items(self, *args) -> None:
        for item in self.selected_items:
            self.engine = item.title
        self.visibility = False


class BrowserHome(CScreen):
    dropdown = ObjectProperty()

    def on_kv_post(self, base_widget) -> None:
        self.dropdown = EngineDropdown(master=self.ids.engine_btn)
        return super().on_kv_post(base_widget)


KV = """
<EngineOption>:
    adaptive: [False, True]
    padding: [dp(16), dp(12)]
    spacing: dp(12)
    bg_color: app.layer_selected_01 if self.selected else app.transparent
    on_press: self.selected = True

    CIcon:
        icon: "search"
        pos_hint: {"center_y": 0.5}

    CLabel:
        text: root.title
        pos_hint: {"center_y": 0.5}

<EngineDropdown>:
    width: dp(220)
    padding: dp(8)
    shadow_color: [0, 0, 0, 0.2]
    shadow_blur_radius: dp(8)

    EngineOption:
        title: "Google"
        default: True

    EngineOption:
        title: "DuckDuckGo"

<BrowserHome>:
    CTextInputLayoutCircular:
        id: search_bar
        radius: self.height / 2
        size_hint_x: None
        width: dp(520)
        pos_hint: {"center_x": 0.5, "center_y": 0.6}
        line_color_focus: app.interactive

        CButtonCircular:
            id: engine_btn
            icon: "globe"
            role: "Large Productive"
            spacing: 0
            radius: self.height / 2
            bg_color: app.transparent
            text_color: app.icon_primary
            text_color_hover: app.icon_primary
            text_color_focus: app.icon_primary
            pos: dp(4), 0
            on_press:
                root.dropdown.visibility = True

        CTextInput:
            id: query_input
            baseline_color: app.transparent
            padding: [dp(56), dp(12), dp(56), dp(12)]
            multiline: False
            hint_text: f"Search {root.dropdown.engine if root.dropdown else 'Google'}..."

        CTextInputTrailingIconButton:
            icon: "search"
            spacing: 0
            on_press:
                print("Search:", query_input.text)
"""


class MyApp(CarbonApp):
    def build(self) -> BrowserHome:
        Builder.load_string(KV)
        return BrowserHome()


if __name__ == "__main__":
    MyApp().run()
