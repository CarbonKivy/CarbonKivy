from __future__ import annotations

__all__ = ("CTooltip",)

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.properties import (
    ColorProperty,
    NumericProperty,
    OptionProperty,
    StringProperty,
    VariableListProperty,
)
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.widget import Widget

from carbonkivy.utils import get_widget_window_bounds


class CTooltip(BoxLayout):

    bg_color = ColorProperty()

    text_color = ColorProperty()

    element_x = NumericProperty(0)

    pointer = OptionProperty("Downward", options=["Upward", "Downward"])

    _pointer = OptionProperty("Upward", options=["Upward", "Downward"])

    text = StringProperty()

    radius = VariableListProperty(length=4)

    margin = NumericProperty(None, allownone=True)

    def __init__(self, **kwargs) -> None:
        self._bound_instance: Widget | None = None
        super(CTooltip, self).__init__(**kwargs)

    def _sync_layout(self) -> None:
        # Run two layout passes with label texture updates so adaptive height
        # is finalized before computing popup position and adding to Window.
        self.do_layout()
        for child in self.children:
            if hasattr(child, "texture_update"):
                child.texture_update()
        self.height = self.minimum_height
        self.do_layout()

    def _reposition(self, *args) -> None:
        if self._bound_instance is not None and self.parent is not None:
            self.update_pos(self._bound_instance)

    def _unbind_listeners(self) -> None:
        if self._bound_instance is not None:
            self._bound_instance.unbind(pos=self._reposition, size=self._reposition)
            self._bound_instance = None
        self.unbind(size=self._reposition)
        Window.unbind(on_resize=self._reposition)
        Clock.unschedule(self._reposition)

    def update_pos(self, instance: Widget, *args) -> None:
        if instance is None or not instance.get_root_window():
            return

        margin = dp(8) if self.margin is None else self.margin
        gap = dp(12)
        left, bottom, right, top = get_widget_window_bounds(instance)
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
        self.element_x = max(pos_x + dp(12), min(center_x, pos_x + self.width - dp(12)))

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            super().on_touch_down(touch)
            return True
        return super().on_touch_down(touch)

    def on_touch_up(self, touch):
        if self.collide_point(*touch.pos):
            super().on_touch_up(touch)
            return True
        return super().on_touch_up(touch)

    def set_visibility(self, instance: Widget, visibility: bool, *args) -> None:
        if visibility:
            if instance is None or not instance.get_root_window():
                return
            self._unbind_listeners()
            self._bound_instance = instance
            self._sync_layout()
            self.update_pos(instance)
            if self.parent is None:
                Window.add_widget(self)
            instance.bind(pos=self._reposition, size=self._reposition)
            self.bind(size=self._reposition)
            Window.bind(on_resize=self._reposition)
            Clock.schedule_once(self._reposition, 0)
        else:
            self._unbind_listeners()
            if instance is not None:
                try:
                    instance.unbind(pos=self._reposition, size=self._reposition)
                except Exception:
                    pass
            if self in Window.children:
                Window.remove_widget(self)
