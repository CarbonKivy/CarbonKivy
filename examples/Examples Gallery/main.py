from __future__ import annotations

import importlib.util
import os
import subprocess
import sys

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Line
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty,
    ListProperty,
    NumericProperty,
    StringProperty,
)

from carbonkivy.app import CarbonApp
from carbonkivy.uix.boxlayout import CBoxLayout
from carbonkivy.uix.button import CButtonCircular
from carbonkivy.uix.notification import CNotificationToast
from carbonkivy.uix.screen import CScreen

EXAMPLES_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HAS_KAKI = importlib.util.find_spec("kaki") is not None

CATEGORIES = [
    "All",
    "Getting Started",
    "Elements",
    "Behaviors",
    "Effects",
    "UIX",
    "Patterns",
    "Templates",
    "DevTools",
]

# Ordered catalog matching all examples documented for CarbonKivy
EXAMPLES: list[dict] = [
    {
        "name": "Quickstart",
        "dir": "Quickstart",
        "category": "Getting Started",
        "desc": "Multi-screen starter app with CToggle theme switching and CNotificationToast.",
    },
    {
        "name": "Color",
        "dir": "Color",
        "category": "Elements",
        "desc": "Browse all Carbon thematic and static color tokens in a RecycleView grid.",
    },
    {
        "name": "Themes",
        "dir": "Themes",
        "category": "Elements",
        "desc": "Switch live between White, Gray10, Gray90, and Gray100 themes.",
    },
    {
        "name": "Layering",
        "dir": "Layering",
        "category": "Elements",
        "desc": "Carbon surface hierarchy (background -> layer_01 -> layer_02) and inputs.",
    },
    {
        "name": "Behaviors",
        "dir": "Behaviors",
        "category": "Behaviors",
        "desc": "RoundedCard, ElevatedCard (BoxShadow), and HoverCard mixins.",
    },
    {
        "name": "DeclarativeBehavior",
        "dir": "DeclarativeBehavior",
        "category": "Behaviors",
        "desc": "Pure-Python nested widget tree construction with get_ids() lookup.",
    },
    {
        "name": "FrostedGlass",
        "dir": "FrostedGlass",
        "category": "Effects",
        "desc": "Real-time FBO golden-angle spiral blur frosted glass panel.",
    },
    {
        "name": "GradientEffect",
        "dir": "GradientEffect",
        "category": "Effects",
        "desc": "GLSL animated linear wave and radial Carbon gradient cards.",
    },
    {
        "name": "Shimmer",
        "dir": "shimmer",
        "category": "Effects",
        "desc": "Skeleton loading shimmer shader with toggleable shimmering state.",
    },
    {
        "name": "Buttons",
        "dir": "Buttons",
        "category": "UIX",
        "desc": "Primary, Secondary, Tertiary, Ghost, Danger, and CButtonCircular buttons.",
    },
    {
        "name": "Checkbox",
        "dir": "Checkbox",
        "category": "UIX",
        "desc": "CCheckbox group with live active counter and Carbon helper text.",
    },
    {
        "name": "CodeSnippet",
        "dir": "CodeSnippet",
        "category": "UIX",
        "desc": "Pygments syntax-highlighted Python and JSON snippets with copy button.",
    },
    {
        "name": "DatePicker",
        "dir": "DatePicker",
        "category": "UIX",
        "desc": "CDatePicker calendar popover anchored to a read-only date input.",
    },
    {
        "name": "Divider",
        "dir": "Divider",
        "category": "UIX",
        "desc": "Horizontal and vertical CDivider separators inside a settings card.",
    },
    {
        "name": "Dropdown",
        "dir": "Dropdown",
        "category": "UIX",
        "desc": "Single-select CDropdown using SelectionBehavior and SelectableBehavior.",
    },
    {
        "name": "Fileuploader",
        "dir": "Fileuploader",
        "category": "UIX",
        "desc": "Native OS file picker with single/multi-select and CImage preview.",
    },
    {
        "name": "FocusContainer",
        "dir": "FocusContainer",
        "category": "UIX",
        "desc": "Interactive focusable rows with hover state and Carbon focus ring.",
    },
    {
        "name": "Icons",
        "dir": "Icons",
        "category": "UIX",
        "desc": "Searchable/scrollable RecycleView of every glyph in ibm_icons.",
    },
    {
        "name": "Image",
        "dir": "Image",
        "category": "UIX",
        "desc": "16:9 aspect-ratio CImage product card.",
    },
    {
        "name": "Label",
        "dir": "Label",
        "category": "UIX",
        "desc": "IBM Plex Sans/Serif/Mono typography and CLabelNeutralCircular badges.",
    },
    {
        "name": "Links",
        "dir": "Links",
        "category": "UIX",
        "desc": "CLink normal, visited, active, disabled, and icon-only states.",
    },
    {
        "name": "Loading",
        "dir": "Loading",
        "category": "UIX",
        "desc": "Large, Small, and CLoadingLayout overlay loading indicators.",
    },
    {
        "name": "Modal",
        "dir": "Modal",
        "category": "UIX",
        "desc": "CModal dialog with header, input body, footer CTAs, and close button.",
    },
    {
        "name": "Notification",
        "dir": "Notification",
        "category": "UIX",
        "desc": "Inline and Toast notifications across Info, Error, Success, and Warning.",
    },
    {
        "name": "Radio",
        "dir": "Radio",
        "category": "UIX",
        "desc": "Mutually exclusive CRadioGroup / CRadioButton selection list.",
    },
    {
        "name": "Responsive Grid",
        "dir": "Responsive Grid",
        "category": "UIX",
        "desc": "CGridLayout automatically reflowing columns as the window resizes.",
    },
    {
        "name": "ScreenManager",
        "dir": "ScreenManager",
        "category": "UIX",
        "desc": "Two-screen navigation using CScreenManager and CScreen.",
    },
    {
        "name": "ScrollView",
        "dir": "ScrollView",
        "category": "UIX",
        "desc": "CScrollView with ElasticScrollEffect overscroll bounce physics.",
    },
    {
        "name": "SelectionLayout",
        "dir": "SelectionLayout",
        "category": "UIX",
        "desc": "CSelectionLayout tracking multi-selected items with accent indicators.",
    },
    {
        "name": "Tabs",
        "dir": "Tabs",
        "category": "UIX",
        "desc": "Scrollable CTabHeader with icons switching CTabManager views.",
    },
    {
        "name": "TextInput",
        "dir": "TextInput",
        "category": "UIX",
        "desc": "Rectangular password toggle field and circular pill search input.",
    },
    {
        "name": "Toggle",
        "dir": "Toggle",
        "category": "UIX",
        "desc": "Large (live Dark Theme) and Small CToggle binary switches.",
    },
    {
        "name": "Toggletip",
        "dir": "Toggletip",
        "category": "UIX",
        "desc": "Draggable trigger button with interactive CToggletip popover.",
    },
    {
        "name": "Tooltip",
        "dir": "Tooltip",
        "category": "UIX",
        "desc": "Draggable trigger button with edge-flipping CTooltip.",
    },
    {
        "name": "UI Shell Header",
        "dir": "UI Shell Header",
        "category": "UIX",
        "desc": "UIShellHeader, UIShellLeftPanel drawer, and UIShellRightPanel.",
    },
    {
        "name": "Floating Pill",
        "dir": "Floating Pill",
        "category": "Patterns",
        "desc": "Elevated rounded FloatingToolbar switching across 5 screens.",
    },
    {
        "name": "Login Page",
        "dir": "Login Page",
        "category": "Patterns",
        "desc": "ElasticScrollView sign-in form with password eye toggle and terms check.",
    },
    {
        "name": "Pill Search Bar",
        "dir": "Pill Search Bar",
        "category": "Patterns",
        "desc": "Omnibox search bar with dynamic search-engine CDropdown selector.",
    },
    {
        "name": "Filter Toolbar",
        "dir": "Filter Toolbar",
        "category": "Patterns",
        "desc": "Analytics toolbar combining CDatePicker, CDropdown, and vertical CDivider.",
    },
    {
        "name": "Tabbed Modal",
        "dir": "Tabbed Modal",
        "category": "Patterns",
        "desc": "ProfileEditorModal embedding CTabLayout inside a CModal.",
    },
    {
        "name": "EdgeToEdge",
        "dir": "EdgeToEdge",
        "category": "Patterns",
        "desc": "Custom Android system bar colors via defaults=False and update_system_ui.",
    },
    {
        "name": "Authorization System",
        "dir": "Authorization System",
        "category": "Templates",
        "desc": "Full-screen image backdrop login card with social sign-in buttons.",
    },
    {
        "name": "Portfolio Page",
        "dir": "Portfolio Page",
        "category": "Templates",
        "desc": "Editorial showcase page with hero CImage, CLink, and typography.",
    },
    {
        "name": "Product Page",
        "dir": "Product Page",
        "category": "Templates",
        "desc": "E-commerce product screen with selectable sizes, colors, and CTA.",
    },
    {
        "name": "Cheatsheet Template",
        "dir": "Cheatsheet Template",
        "category": "DevTools",
        "desc": "LiveApp template demonstrating notifications, tiles, and hot reload.",
        "requires_kaki": True,
    },
    {
        "name": "HotReloading",
        "dir": "HotReloading",
        "category": "DevTools",
        "desc": "Minimal LiveApp kvlang hot-reloading starter template.",
        "requires_kaki": True,
    },
]

KV = """
<CategoryChip>:
    role: "Small"
    radius: self.height / 2
    bg_color: app.interactive if self.selected else app.layer_01
    text_color: app.text_on_color if self.selected else app.text_primary
    text_color_hover: app.text_on_color if self.selected else app.text_primary
    text_color_focus: app.text_on_color if self.selected else app.text_primary
    hover_color: app.button_primary_hover if self.selected else app.layer_hover_01

<ExampleRow>:
    orientation: "vertical"
    adaptive: [False, True]
    padding: [dp(16), dp(14)]
    spacing: dp(10)
    bg_color: app.layer_selected_01 if self.is_selected else app.layer_01
    hover_color: app.layer_hover_01

    CBoxLayout:
        adaptive: [False, True]
        spacing: dp(8)

        CLabelNeutral:
            text: f"{root.index_num:02d}"
            style: "code_02"
            color: app.text_secondary
            pos_hint: {"center_y": 0.5}

        CLabelNeutral:
            text: root.example_name
            style: "heading_02"
            pos_hint: {"center_y": 0.5}

        Widget:

        CLabelNeutralCircular:
            text: root.category
            style: "label_01"
            padding: [dp(8), dp(2)]
            bg_color: app.layer_02
            color: app.text_secondary
            radius: [self.height / 2]
            pos_hint: {"center_y": 0.5}

    CLabel:
        text: root.description
        style: "body_01"
        color: app.text_secondary

    CBoxLayout:
        adaptive: [False, True]
        spacing: dp(8)

        CLabelNeutralCircular:
            text: root.status_text
            style: "label_01"
            weight_style: "SemiBold"
            padding: [dp(10), dp(4)]
            bg_color: root.status_bg
            color: root.status_fg
            radius: [self.height / 2]
            pos_hint: {"center_y": 0.5}

        Widget:

        CButtonGhost:
            text: "Run"
            icon: "play--filled--alt"
            role: "Small"
            pos_hint: {"center_y": 0.5}
            on_press:
                app.select_and_run(root.master_index)

CScreen:
    UIShellLayout:
        CBoxLayout:
            orientation: "vertical"
            padding: [0, dp(56), 0, 0]

            CBoxLayout:
                orientation: "vertical"
                adaptive: [False, True]
                padding: [dp(20), dp(16)]
                spacing: dp(12)
                bg_color: app.layer_01

                CBoxLayout:
                    adaptive: [False, True]
                    spacing: dp(12)

                    CButtonPrimary:
                        text: "Stop Sequence" if app.sequence_running else "Run All One by One"
                        icon: "stop--filled--alt" if app.sequence_running else "play--filled--alt"
                        role: "Medium"
                        bg_color: app.support_error if app.sequence_running else app.button_primary
                        hover_color: app.button_danger_hover if app.sequence_running else app.button_primary_hover
                        active_color: app.button_danger_active if app.sequence_running else app.button_primary_active
                        on_press:
                            app.toggle_sequence()

                    CButtonSecondary:
                        text: "Prev"
                        icon: "arrow--left"
                        role: "Medium"
                        on_press:
                            app.step_prev()

                    CButtonTertiary:
                        text: "Run Current"
                        icon: "launch"
                        role: "Medium"
                        on_press:
                            app.run_current()

                    CButtonSecondary:
                        text: "Next"
                        icon: "arrow--right"
                        role: "Medium"
                        on_press:
                            app.step_next()

                    CButtonGhost:
                        text: "Skip"
                        icon: "skip--forward"
                        role: "Medium"
                        cstate: "normal" if app.active_process_running else "disabled"
                        on_press:
                            app.skip_current()

                    Widget:
                        size_hint_y: None
                        height: dp(1)

                    CLabelNeutral:
                        text: "Auto-Advance (3s)"
                        style: "body_compact_01"
                        pos_hint: {"center_y": 0.5}

                    CToggle:
                        role: "Small"
                        active: app.auto_advance
                        pos_hint: {"center_y": 0.5}
                        on_toggle:
                            app.auto_advance = self.active

                CBoxLayout:
                    adaptive: [False, True]
                    spacing: dp(16)

                    CTextInputLayoutCircular:
                        size_hint_x: 0.45
                        radius: self.height / 2

                        CTextInput:
                            id: search_input
                            hint_text: "Search examples (e.g. button, gradient, modal)..."
                            baseline_color: app.transparent
                            multiline: False
                            on_text:
                                app.set_search(self.text)

                        CTextInputTrailingIconButton:
                            icon: "close" if search_input.text else "search"
                            spacing: 0
                            on_press:
                                search_input.text = ""

                    CScrollView:
                        size_hint_x: 0.55
                        size_hint_y: None
                        height: dp(40)
                        do_scroll_y: False

                        CBoxLayout:
                            id: category_bar
                            adaptive: [True, True]
                            spacing: dp(6)
                            pos_hint: {"center_y": 0.5}

                CBoxLayout:
                    adaptive: [False, True]
                    spacing: dp(12)

                    CLabel:
                        text: app.status_banner
                        style: "helper_text_01"
                        color: app.text_secondary

            CDivider:

            CScrollView:
                do_scroll_x: False

                CGridLayout:
                    id: examples_list
                    responsive: True
                    min_cols: 1
                    max_cols: 2
                    cols: 2
                    scale_width: dp(360)
                    adaptive: [False, True]
                    padding: dp(20)
                    spacing: dp(12)

    UIShell:
        id: header_shell

        UIShellHeader:
            UIShellHeaderName:
                markup: True
                text: "[b]CarbonKivy[/b] Examples Gallery"

            CAnchorLayout:
                anchor_x: "right"

                CBoxLayout:
                    adaptive: [True, True]
                    spacing: dp(8)
                    pos_hint: {"center_y": 0.5}

                    CLabelNeutralCircular:
                        text: f"{len(app.filtered_indices)} / {len(app.all_examples)} examples"
                        style: "label_01"
                        padding: [dp(10), dp(4)]
                        bg_color: app.layer_01
                        color: app.text_primary
                        radius: [self.height / 2]
                        pos_hint: {"center_y": 0.5}

                    UIShellButton:
                        icon: "contrast"
                        on_press:
                            app.theme = "Gray100" if app.theme == "White" else "White"
"""


class CategoryChip(CButtonCircular):
    selected = BooleanProperty(False)


class ExampleRow(CBoxLayout):
    master_index = NumericProperty(0)
    index_num = NumericProperty(1)
    example_name = StringProperty("")
    category = StringProperty("")
    description = StringProperty("")
    is_selected = BooleanProperty(False)
    status_text = StringProperty("READY")
    status_bg = ListProperty([0.88, 0.88, 0.88, 1])
    status_fg = ListProperty([0.09, 0.09, 0.09, 1])

    def __init__(self, **kwargs) -> None:
        self._accent_color: Color | None = None
        self._accent_line: Line | None = None
        self._line_trigger = Clock.create_trigger(self._update_accent_line, 0)
        super().__init__(**kwargs)
        self.bind(
            pos=self._schedule_accent_line,
            size=self._schedule_accent_line,
            is_selected=self._schedule_accent_line,
        )

    def on_kv_post(self, base_widget) -> None:
        with self.canvas.after:
            self._accent_color = Color(rgba=[0, 0, 0, 0])
            self._accent_line = Line(
                width=dp(2),
                cap="square",
                points=[self.x + dp(2), self.y + dp(2), self.x + dp(2), self.top - dp(2)],
            )
        Clock.schedule_once(self._update_accent_line, 0)
        return super().on_kv_post(base_widget)

    def _schedule_accent_line(self, *args) -> None:
        self._line_trigger()

    def _update_accent_line(self, *args) -> None:
        if not self._accent_color or not self._accent_line:
            return
        app = CarbonApp.get_running_app()
        self._accent_color.rgba = (
            list(app.border_interactive) if (app and self.is_selected) else [0, 0, 0, 0]
        )
        self._accent_line.points = [
            self.x + dp(2),
            self.y + dp(2),
            self.x + dp(2),
            self.top - dp(2),
        ]

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            handled = super().on_touch_down(touch)
            app = CarbonApp.get_running_app()
            if app and not handled:
                app.select_index(self.master_index)
            return handled
        return super().on_touch_down(touch)


class ExamplesGalleryApp(CarbonApp):
    all_examples = ListProperty(EXAMPLES)
    filtered_indices = ListProperty([])
    selected_master_index = NumericProperty(0)
    selected_category = StringProperty("All")
    search_query = StringProperty("")
    sequence_running = BooleanProperty(False)
    active_process_running = BooleanProperty(False)
    auto_advance = BooleanProperty(False)
    status_banner = StringProperty(
        "Select an example and click Run Current, or click Run All One by One."
    )

    def __init__(self, **kwargs) -> None:
        self._process: subprocess.Popen | None = None
        self._poll_ev = None
        self._auto_ev = None
        self._seq_pos = 0
        self._rows: dict[int, ExampleRow] = {}
        self._statuses: dict[int, str] = {}
        super().__init__(**kwargs)

    def build(self) -> CScreen:
        Window.size = (1120, 720)
        self.root_screen = Builder.load_string(KV)
        self._build_category_chips()
        self._apply_filters()
        return self.root_screen

    def on_theme(self, *args) -> None:
        super().on_theme(*args)
        for idx, row in self._rows.items():
            self._apply_row_status_style(row, self._statuses.get(idx, "READY"))
            row._schedule_accent_line()

    def on_stop(self) -> None:
        self._terminate_child()
        return super().on_stop()

    def _build_category_chips(self) -> None:
        bar = self.root_screen.ids.category_bar
        bar.clear_widgets()
        self._chips = {}
        for cat in CATEGORIES:
            chip = CategoryChip(
                text=cat,
                selected=(cat == self.selected_category),
            )
            chip.bind(on_press=lambda inst, c=cat: self.set_category(c))
            bar.add_widget(chip)
            self._chips[cat] = chip

    def set_category(self, category: str) -> None:
        self.selected_category = category
        for cat, chip in self._chips.items():
            chip.selected = cat == category
        self._apply_filters()

    def set_search(self, query: str) -> None:
        self.search_query = query.strip().lower()
        self._apply_filters()

    def _apply_filters(self) -> None:
        indices = []
        for idx, item in enumerate(EXAMPLES):
            if self.selected_category != "All" and item["category"] != self.selected_category:
                continue
            if self.search_query:
                haystack = f"{item['name']} {item['category']} {item['desc']}".lower()
                if self.search_query not in haystack:
                    continue
            indices.append(idx)

        self.filtered_indices = indices
        if indices and self.selected_master_index not in indices:
            self.selected_master_index = indices[0]
        self._rebuild_rows()

    def _rebuild_rows(self) -> None:
        container = self.root_screen.ids.examples_list
        container.clear_widgets()
        self._rows.clear()

        for display_idx, master_idx in enumerate(self.filtered_indices, start=1):
            item = EXAMPLES[master_idx]
            default_status = (
                "NEEDS KAKI"
                if (item.get("requires_kaki") and not HAS_KAKI)
                else "READY"
            )
            status = self._statuses.setdefault(master_idx, default_status)
            row = ExampleRow(
                master_index=master_idx,
                index_num=display_idx,
                example_name=item["name"],
                category=item["category"],
                description=item["desc"],
                is_selected=(master_idx == self.selected_master_index),
            )
            self._apply_row_status_style(row, status)
            container.add_widget(row)
            self._rows[master_idx] = row

    def _apply_row_status_style(self, row: ExampleRow, status: str) -> None:
        row.status_text = status
        if status == "RUNNING":
            row.status_bg = self.interactive
            row.status_fg = self.text_on_color
        elif status == "PASSED":
            row.status_bg = self.support_success
            row.status_fg = self.text_on_color
        elif status == "FAILED":
            row.status_bg = self.support_error
            row.status_fg = self.text_on_color
        elif status in ("SKIPPED", "NEEDS KAKI"):
            row.status_bg = self.support_warning
            row.status_fg = [0.09, 0.09, 0.09, 1]
        else:
            row.status_bg = self.layer_02
            row.status_fg = self.text_secondary

    def _set_status(self, master_idx: int, status: str) -> None:
        self._statuses[master_idx] = status
        if master_idx in self._rows:
            self._apply_row_status_style(self._rows[master_idx], status)

    def select_index(self, master_idx: int) -> None:
        self.selected_master_index = master_idx
        for idx, row in self._rows.items():
            row.is_selected = idx == master_idx

    def select_and_run(self, master_idx: int) -> None:
        if self.sequence_running:
            self.stop_sequence()
        self.select_index(master_idx)
        self._launch_example(master_idx)

    def run_current(self) -> None:
        if not self.filtered_indices:
            return
        if self.sequence_running:
            self.stop_sequence()
        self._launch_example(self.selected_master_index)

    def step_prev(self) -> None:
        if not self.filtered_indices:
            return
        if self.selected_master_index in self.filtered_indices:
            pos = self.filtered_indices.index(self.selected_master_index)
            pos = (pos - 1) % len(self.filtered_indices)
        else:
            pos = 0
        self.select_index(self.filtered_indices[pos])
        if self.sequence_running:
            self._seq_pos = pos
            self._launch_example(self.filtered_indices[pos])

    def step_next(self) -> None:
        if not self.filtered_indices:
            return
        if self.selected_master_index in self.filtered_indices:
            pos = self.filtered_indices.index(self.selected_master_index)
            pos = (pos + 1) % len(self.filtered_indices)
        else:
            pos = 0
        self.select_index(self.filtered_indices[pos])
        if self.sequence_running:
            self._seq_pos = pos
            self._launch_example(self.filtered_indices[pos])

    def toggle_sequence(self) -> None:
        if self.sequence_running:
            self.stop_sequence()
        else:
            self.start_sequence()

    def start_sequence(self) -> None:
        if not self.filtered_indices:
            return
        self.sequence_running = True
        if self.selected_master_index in self.filtered_indices:
            self._seq_pos = self.filtered_indices.index(self.selected_master_index)
        else:
            self._seq_pos = 0
        self._run_sequence_step()

    def stop_sequence(self) -> None:
        self.sequence_running = False
        self._terminate_child()
        self.status_banner = "Sequence stopped."

    def skip_current(self) -> None:
        if not self.active_process_running:
            return
        self._set_status(self.selected_master_index, "SKIPPED")
        self._terminate_child()
        if self.sequence_running:
            self._advance_sequence()

    def _run_sequence_step(self) -> None:
        if not self.sequence_running:
            return
        if self._seq_pos >= len(self.filtered_indices):
            self.sequence_running = False
            self.status_banner = (
                f"Completed all {len(self.filtered_indices)} examples in current view."
            )
            CNotificationToast(
                title="Examples Complete",
                subtitle=self.status_banner,
                status="Success",
                time_caption_enabled=True,
            ).open()
            return

        master_idx = self.filtered_indices[self._seq_pos]
        item = EXAMPLES[master_idx]
        if item.get("requires_kaki") and not HAS_KAKI:
            self._set_status(master_idx, "SKIPPED")
            self._seq_pos += 1
            Clock.schedule_once(lambda *_: self._run_sequence_step(), 0.05)
            return

        self.select_index(master_idx)
        self._launch_example(master_idx)

    def _advance_sequence(self) -> None:
        if not self.sequence_running:
            return
        self._seq_pos += 1
        Clock.schedule_once(lambda *_: self._run_sequence_step(), 0.15)

    def _launch_example(self, master_idx: int) -> None:
        self._terminate_child()
        item = EXAMPLES[master_idx]
        if item.get("requires_kaki") and not HAS_KAKI:
            self._set_status(master_idx, "NEEDS KAKI")
            CNotificationToast(
                title="Optional dependency required",
                subtitle=f"{item['name']} requires 'kaki'. Install with: pip install kaki",
                status="Warning",
                time_caption_enabled=True,
            ).open()
            return

        example_dir = os.path.join(EXAMPLES_ROOT, item["dir"])
        script_path = os.path.join(example_dir, "main.py")
        if not os.path.exists(script_path):
            self._set_status(master_idx, "FAILED")
            self.status_banner = f"Missing script: {script_path}"
            return

        self._running_master_index = master_idx
        self._set_status(master_idx, "RUNNING")
        pos_label = (
            f"[{self._seq_pos + 1}/{len(self.filtered_indices)}] "
            if self.sequence_running
            else ""
        )
        self.status_banner = (
            f"{pos_label}Running {item['name']} — close its window to continue."
            if not self.auto_advance
            else f"{pos_label}Running {item['name']} (auto-advancing in 3s)..."
        )

        self._process = subprocess.Popen(
            [sys.executable, script_path],
            cwd=example_dir,
        )
        self.active_process_running = True
        self._poll_ev = Clock.schedule_interval(self._poll_child, 0.15)
        if self.auto_advance:
            self._auto_ev = Clock.schedule_once(self._auto_close_child, 3.0)

    def _auto_close_child(self, *args) -> None:
        self._auto_ev = None
        if self._process and self._process.poll() is None:
            self._process.terminate()
            try:
                self._process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                self._process.kill()
            self._on_child_finished(0)

    def _poll_child(self, *args) -> None:
        if not self._process:
            return
        code = self._process.poll()
        if code is not None:
            self._on_child_finished(code)

    def _on_child_finished(self, returncode: int) -> None:
        if self._poll_ev:
            self._poll_ev.cancel()
            self._poll_ev = None
        if self._auto_ev:
            self._auto_ev.cancel()
            self._auto_ev = None

        self._process = None
        self.active_process_running = False
        idx = getattr(self, "_running_master_index", self.selected_master_index)

        if self._statuses.get(idx) != "SKIPPED":
            self._set_status(idx, "PASSED" if returncode == 0 else "FAILED")
            if returncode != 0:
                self.status_banner = f"{EXAMPLES[idx]['name']} exited with code {returncode}."
                CNotificationToast(
                    title="Example Exited With Error",
                    subtitle=f"{EXAMPLES[idx]['name']} returned exit code {returncode}.",
                    status="Error",
                    time_caption_enabled=True,
                ).open()
            else:
                self.status_banner = f"Finished {EXAMPLES[idx]['name']}."

        if self.sequence_running:
            self._advance_sequence()

    def _terminate_child(self) -> None:
        if self._poll_ev:
            self._poll_ev.cancel()
            self._poll_ev = None
        if self._auto_ev:
            self._auto_ev.cancel()
            self._auto_ev = None
        if self._process and self._process.poll() is None:
            self._process.terminate()
            try:
                self._process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                self._process.kill()
        self._process = None
        self.active_process_running = False


if __name__ == "__main__":
    ExamplesGalleryApp().run()
