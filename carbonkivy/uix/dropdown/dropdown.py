from __future__ import annotations

__all__ = ("CDropdown",)

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty,
    NumericProperty,
    ObjectProperty,
    OptionProperty,
)
from kivy.uix.widget import Widget

from carbonkivy.behaviors import ElevationBehavior
from carbonkivy.uix.boxlayout import CBoxLayout
from carbonkivy.utils import get_widget_window_bounds, point_in_widget


class CDropdown(CBoxLayout, ElevationBehavior):

    visibility = BooleanProperty(False, allownone=True)

    master = ObjectProperty(None, allownone=True)

    margin = NumericProperty(None, allownone=True)

    pointer = OptionProperty("Upward", options=["Upward", "Downward"])

    _pointer = OptionProperty("Upward", options=["Upward", "Downward"])

    def __init__(self, **kwargs) -> None:
        self._bound_master: Widget | None = None
        super(CDropdown, self).__init__(**kwargs)

    def _sync_layout(self) -> None:
        self.do_layout()
        if self.adaptive[1]:
            self.height = self.minimum_height
            self.do_layout()

    def _reposition(self, *args) -> None:
        if self.visibility and self.master is not None:
            self.update_pos(self.master)

    def _unbind_listeners(self) -> None:
        if self._bound_master is not None:
            self._bound_master.unbind(pos=self._reposition, size=self._reposition)
            self._bound_master = None
        self.unbind(size=self._reposition)
        Window.unbind(on_resize=self._reposition)
        Clock.unschedule(self._reposition)

    def update_pos(self, instance: Widget, *args) -> None:
        target = instance or self.master
        if target is None or not target.get_root_window():
            return

        margin = dp(8) if self.margin is None else self.margin
        gap = dp(12)
        left, bottom, right, top = get_widget_window_bounds(target)
        center_x = (left + right) / 2

        pos_x = center_x - self.width / 2
        max_x = max(margin, Window.width - self.width - margin)
        pos_x = max(margin, min(pos_x, max_x))

        space_above = Window.height - top - margin - gap
        space_below = bottom - margin - gap

        if self.pointer == "Downward":
            if space_above >= self.height:
                self._pointer = "Downward"
                pos_y = top + gap
            elif space_below >= self.height:
                self._pointer = "Upward"
                pos_y = bottom - self.height - gap
            elif space_below >= space_above:
                self._pointer = "Upward"
                pos_y = bottom - self.height - gap
            else:
                self._pointer = "Downward"
                pos_y = top + gap
        else:
            if space_below >= self.height:
                self._pointer = "Upward"
                pos_y = bottom - self.height - gap
            elif space_above >= self.height:
                self._pointer = "Downward"
                pos_y = top + gap
            elif space_above >= space_below:
                self._pointer = "Downward"
                pos_y = top + gap
            else:
                self._pointer = "Upward"
                pos_y = bottom - self.height - gap

        max_y = max(margin, Window.height - self.height - margin)
        pos_y = max(margin, min(pos_y, max_y))
        self.pos = (pos_x, pos_y)

    def _point_in_master(self, pos: tuple[float, float]) -> bool:
        return point_in_widget(self.master, pos)

    def on_touch_up(self, touch):
        if not self.visibility:
            return super().on_touch_up(touch)
        if self.collide_point(*touch.pos):
            super().on_touch_up(touch)
            return True
        return super().on_touch_up(touch)

    def on_touch_down(self, touch):
        if not self.visibility:
            return super().on_touch_down(touch)
        if not self.collide_point(*touch.pos) and not self._point_in_master(touch.pos):
            self.visibility = False
            return True
        if self.collide_point(*touch.pos):
            super().on_touch_down(touch)
            return True
        return super().on_touch_down(touch)

    def on_visibility(self, *args) -> None:
        Clock.unschedule(self.set_visibility)
        Clock.schedule_once(self.set_visibility, 0)

    def set_visibility(self, *args) -> None:
        if self.visibility:
            if self.master is None or not self.master.get_root_window():
                return
            self._unbind_listeners()
            self._sync_layout()
            self.update_pos(self.master)
            if self.parent is None:
                Window.add_widget(self)
            self._bound_master = self.master
            self.master.bind(pos=self._reposition, size=self._reposition)
            self.bind(size=self._reposition)
            Window.bind(on_resize=self._reposition)
            Clock.schedule_once(self._reposition, 0)
        else:
            self._unbind_listeners()
            if self in Window.children:
                Window.remove_widget(self)
