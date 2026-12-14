from __future__ import annotations

__all__ = ("CGridLayout",)

from kivy.clock import Clock, mainthread
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.properties import BooleanProperty, NumericProperty, OptionProperty
from kivy.uix.gridlayout import GridLayout

from carbonkivy.behaviors import (
    AdaptiveBehavior,
    BackgroundColorBehaviorRectangular,
    DeclarativeBehavior,
)


class CGridLayout(
    DeclarativeBehavior,
    AdaptiveBehavior,
    BackgroundColorBehaviorRectangular,
    GridLayout,
):

    max_cols = NumericProperty(4)
    """
    Maximum number of columns in the grid.
    """

    min_cols = NumericProperty(1)
    """
    Minimum number of columns in the grid.
    """

    max_rows = NumericProperty(4)
    """
    Maximum number of rows in the grid.
    """

    min_rows = NumericProperty(1)
    """
    Minimum number of rows in the grid.
    """

    responsive = BooleanProperty(False)
    """
    Wether to show responsive behavior or not.
    """

    responsive_attr = OptionProperty("cols", options=["cols", "rows", "both"])
    """
    The attribute of the grid for responsive behavior.
    """

    scale_height = NumericProperty(dp(250))
    """
    Height of a single element.
    """

    scale_width = NumericProperty(dp(250))
    """
    Width of a single element.
    """

    def __init__(self, *args, **kwargs) -> None:
        self._adjust_trigger = Clock.create_trigger(self._adjust_responsive, 0)
        super(CGridLayout, self).__init__(*args, **kwargs)

    def _schedule_adjust(self, *args) -> None:
        if self.responsive:
            self._adjust_trigger()

    def _on_window_state(self, *args) -> None:
        if self.responsive:
            self._adjust_trigger()
            Clock.schedule_once(self._adjust_responsive, 0.12)

    def _adjust_responsive(self, *args) -> None:
        if not self.responsive:
            return
        if self.responsive_attr in ("cols", "both"):
            self.adjust_cols()
        if self.responsive_attr in ("rows", "both"):
            self.adjust_rows()

    def on_responsive(self, *args) -> None:
        Window.unbind(
            on_resize=self._schedule_adjust,
            size=self._schedule_adjust,
            on_maximize=self._on_window_state,
            on_restore=self._on_window_state,
        )
        self.unbind(
            width=self._schedule_adjust,
            height=self._schedule_adjust,
            parent=self._schedule_adjust,
        )
        if self.responsive:
            Window.bind(
                on_resize=self._schedule_adjust,
                size=self._schedule_adjust,
                on_maximize=self._on_window_state,
                on_restore=self._on_window_state,
            )
            self.bind(
                width=self._schedule_adjust,
                height=self._schedule_adjust,
                parent=self._schedule_adjust,
            )
            self._adjust_trigger()

    def on_min_cols(self, *args) -> None:
        self._schedule_adjust()

    def on_max_cols(self, *args) -> None:
        self._schedule_adjust()

    def on_scale_width(self, *args) -> None:
        self._schedule_adjust()

    def on_min_rows(self, *args) -> None:
        self._schedule_adjust()

    def on_max_rows(self, *args) -> None:
        self._schedule_adjust()

    def on_scale_height(self, *args) -> None:
        self._schedule_adjust()

    def on_responsive_attr(self, *args) -> None:
        self._schedule_adjust()

    @mainthread
    def adjust_cols(self, *args) -> None:
        width = self.size[0]
        if width <= 0 and self.parent is not None:
            width = self.parent.width
        if width <= 0:
            return
        cols = int(width // max(self.scale_width, 1))
        new_cols = max(self.min_cols, min(self.max_cols, cols))
        if self.cols != new_cols:
            self.cols = new_cols
            self._trigger_layout()
            self.do_layout()
            if hasattr(self.parent, "update_from_scroll"):
                self.parent.update_from_scroll()

    @mainthread
    def adjust_rows(self, *args) -> None:
        height = self.size[1]
        if height <= 0 and self.parent is not None:
            height = self.parent.height
        if height <= 0:
            return
        rows = int(height // max(self.scale_height, 1))
        new_rows = max(self.min_rows, min(self.max_rows, rows))
        if self.rows != new_rows:
            self.rows = new_rows
            self._trigger_layout()
            self.do_layout()
            if hasattr(self.parent, "update_from_scroll"):
                self.parent.update_from_scroll()
