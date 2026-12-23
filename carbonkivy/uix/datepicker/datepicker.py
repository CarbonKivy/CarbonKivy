from __future__ import annotations

__all__ = (
    "CDatePicker",
    "CDatePickerCalendar",
    "CDatePickerDayButton",
    "CDatePickerHeader",
    "CDatePickerHeaderButton",
    "CDatePickerMonthView",
    "CDatePickerNavButton",
    "CDatePickerOptionButton",
    "CDatePickerYearView",
)

import calendar
from datetime import MAXYEAR, MINYEAR, date, timedelta

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty,
    NumericProperty,
    ObjectProperty,
    OptionProperty,
    StringProperty,
)
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.widget import Widget

from carbonkivy.behaviors import (
    ElevationBehavior,
    HoverBehavior,
    SelectableBehavior,
)
from carbonkivy.uix.boxlayout import CBoxLayout
from carbonkivy.uix.button import CButton
from carbonkivy.uix.gridlayout import CGridLayout
from carbonkivy.uix.shell import UIShellButton
from carbonkivy.utils import DEVICE_TYPE


def _coerce_int(value, fallback: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        try:
            return int(float(value))
        except (TypeError, ValueError):
            return fallback


def _month_bounds(year: int, month: int) -> tuple[date, date]:
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, 1), date(year, month, last_day)


class CDatePickerNavButton(UIShellButton):
    def on_disabled(self, instance, value: bool) -> None:
        if value:
            self.hover = False
            self.focus = False
            self.state = "normal"
        super().on_disabled(instance, value)


class CDatePickerHeaderButton(ButtonBehavior, HoverBehavior, CBoxLayout):
    text = StringProperty("")
    active = BooleanProperty(False)
    icon_name = StringProperty("chevron--down")

    def on_disabled(self, instance, value: bool) -> None:
        if value:
            self.hover = False
            self.state = "normal"
        super().on_disabled(instance, value)

    def on_state(self, instance, value: str) -> None:
        if value == "down" and not self.disabled:
            self._bg_color = self.active_color
        else:
            self._bg_color = self.hover_color if self.hover else self.bg_color


class CDatePickerDayButton(CButton, SelectableBehavior):
    day = NumericProperty(0)
    month = NumericProperty(0)
    year = NumericProperty(0)
    is_today = BooleanProperty(False)
    is_current_month = BooleanProperty(False)
    is_empty = BooleanProperty(False)
    date = ObjectProperty(None, allownone=True)
    callback_selection = ObjectProperty(None, allownone=True)

    def on_disabled(self, instance, value: bool) -> None:
        if value:
            self.hover = False
            self.focus = False
            self.state = "normal"
        super().on_disabled(instance, value)

    def on_hover(self, *args) -> None:
        if self.disabled:
            return
        return super().on_hover(*args)

    def on_selected(self, instance, value: bool) -> None:
        lbl = self.ids.get("cbutton_layout_label")
        if lbl:
            lbl.weight_style = "SemiBold" if (value or self.is_today) else "Regular"
        if not self.hover and not self.disabled:
            self._bg_color = self.bg_color
            self._text_color = self.text_color

    def on_is_today(self, instance, value: bool) -> None:
        lbl = self.ids.get("cbutton_layout_label")
        if lbl:
            lbl.weight_style = "SemiBold" if (value or self.selected) else "Regular"

    def on_press(self) -> None:
        if self.disabled or self.is_empty or self.date is None:
            return
        if self.callback_selection:
            self.callback_selection(self.date, self)


class CDatePickerOptionButton(CButton, SelectableBehavior):
    option_value = NumericProperty(0)
    is_current = BooleanProperty(False)
    callback_selection = ObjectProperty(None, allownone=True)

    def on_disabled(self, instance, value: bool) -> None:
        if value:
            self.hover = False
            self.focus = False
            self.state = "normal"
        super().on_disabled(instance, value)

    def on_hover(self, *args) -> None:
        if self.disabled:
            return
        return super().on_hover(*args)

    def on_selected(self, instance, value: bool) -> None:
        lbl = self.ids.get("cbutton_layout_label")
        if lbl:
            lbl.weight_style = "SemiBold" if (value or self.is_current) else "Regular"
        if not self.hover and not self.disabled:
            self._bg_color = self.bg_color
            self._text_color = self.text_color

    def on_is_current(self, instance, value: bool) -> None:
        lbl = self.ids.get("cbutton_layout_label")
        if lbl:
            lbl.weight_style = "SemiBold" if (value or self.selected) else "Regular"

    def on_press(self) -> None:
        if self.disabled:
            return
        if self.callback_selection:
            self.callback_selection(int(self.option_value))


class CDatePickerHeader(CBoxLayout):
    picker = ObjectProperty(None, allownone=True)

    def on_kv_post(self, base_widget) -> None:
        super().on_kv_post(base_widget)
        self._month_btn = self.ids.get("month_btn")
        self._year_btn = self.ids.get("year_btn")
        self._header_info = self.ids.get("header_info")

    def set_view_mode(self, view_mode: str, picker: CDatePicker | None = None) -> None:
        header_info = self.ids.get("header_info")
        month_btn = getattr(self, "_month_btn", None) or self.ids.get("month_btn")
        year_btn = getattr(self, "_year_btn", None) or self.ids.get("year_btn")
        if header_info is None or month_btn is None or year_btn is None:
            return
        month_in = month_btn in header_info.children
        year_in = year_btn in header_info.children
        if view_mode == "years":
            if month_in:
                header_info.remove_widget(month_btn)
            if not year_in:
                header_info.add_widget(year_btn)
        else:
            if not month_in:
                header_info.add_widget(month_btn, index=1 if year_in else 0)
            if not year_in:
                header_info.add_widget(year_btn, index=0)
        self.sync(picker or self.picker)

    def sync(self, picker: CDatePicker | None = None) -> None:
        p = picker or self.picker
        if p is None:
            return
        month_btn = getattr(self, "_month_btn", None) or self.ids.get("month_btn")
        year_btn = getattr(self, "_year_btn", None) or self.ids.get("year_btn")
        prev_btn = self.ids.get("prev_btn")
        next_btn = self.ids.get("next_btn")

        if month_btn is not None:
            month_btn.text = p.month_name
            month_btn.active = p.view_mode == "months"
            month_btn.icon_name = "chevron--up" if p.view_mode == "months" else "chevron--down"
            lbl = month_btn.ids.get("header_btn_label")
            if lbl is not None:
                lbl.text_size = (None, None)
                lbl.texture_update()
        if year_btn is not None:
            year_btn.text = p.year_range_label if p.view_mode == "years" else str(int(p.current_year))
            year_btn.active = p.view_mode == "years"
            year_btn.icon_name = "chevron--up" if p.view_mode == "years" else "chevron--down"
            lbl = year_btn.ids.get("header_btn_label")
            if lbl is not None:
                lbl.text_size = (None, None)
                lbl.texture_update()
        if prev_btn is not None:
            prev_btn.disabled = not p.can_prev
        if next_btn is not None:
            next_btn.disabled = not p.can_next


class CDatePickerCalendar(CGridLayout):
    picker = ObjectProperty(None, allownone=True)
    selected_date = ObjectProperty(None, allownone=True)
    selected_button = ObjectProperty(None, allownone=True)

    def __init__(self, **kwargs) -> None:
        self._day_buttons: list[CDatePickerDayButton] = []
        super().__init__(**kwargs)
        self._build_grid()

    def _build_grid(self) -> None:
        if self._day_buttons:
            return
        for _ in range(42):
            btn = CDatePickerDayButton(
                text="",
                role="Medium",
                callback_selection=self.select_date,
            )
            self._day_buttons.append(btn)
            self.add_widget(btn)

    def _get_picker(self) -> CDatePicker | None:
        if self.picker is not None:
            return self.picker
        node = self.parent
        while node is not None:
            if isinstance(node, CDatePicker):
                return node
            node = node.parent
        return None

    def get_calendar_dates(self, year: int, month: int) -> list[date | None]:
        """Return 42 dates (6x7 Sunday-first grid) for the given month."""
        year = max(MINYEAR, min(MAXYEAR, _coerce_int(year, date.today().year)))
        month = max(1, min(12, _coerce_int(month, date.today().month)))
        first_day = date(year, month, 1)
        # Convert Monday=0..Sunday=6 to Sunday=0..Saturday=6
        first_weekday = (first_day.weekday() + 1) % 7

        dates: list[date | None] = []
        for offset in range(-first_weekday, 42 - first_weekday):
            try:
                dates.append(first_day + timedelta(days=offset))
            except OverflowError:
                dates.append(None)
        return dates

    def update_calendar(self, *args) -> None:
        picker = self._get_picker()
        if picker is None:
            return
        self._build_grid()

        year = max(MINYEAR, min(MAXYEAR, _coerce_int(picker.current_year, picker.today.year)))
        month = max(1, min(12, _coerce_int(picker.current_month, picker.today.month)))
        dates = self.get_calendar_dates(year, month)
        active_selected = picker.selected_date
        self.selected_date = active_selected
        self.selected_button = None

        for btn, calendar_date in zip(self._day_buttons, dates):
            if calendar_date is None:
                if btn.text != "":
                    btn.text = ""
                btn.is_empty = True
                btn.date = None
                btn.day = 0
                btn.month = 0
                btn.year = 0
                btn.is_today = False
                btn.is_current_month = False
                if btn.selected:
                    btn.selected = False
                if not btn.disabled:
                    btn.disabled = True
                continue

            is_current_month = calendar_date.month == month and calendar_date.year == year
            is_today = calendar_date == picker.today
            is_out_of_range = not picker.is_date_in_range(calendar_date)
            is_selected = (
                active_selected is not None
                and calendar_date == active_selected
                and not is_out_of_range
            )

            day_text = str(calendar_date.day)
            if btn.text != day_text:
                btn.text = day_text
            if btn.is_empty:
                btn.is_empty = False
            btn.date = calendar_date
            btn.day = calendar_date.day
            btn.month = calendar_date.month
            btn.year = calendar_date.year
            btn.is_today = is_today
            btn.is_current_month = is_current_month
            if btn.disabled != is_out_of_range:
                btn.disabled = is_out_of_range
            if btn.selected != is_selected:
                btn.selected = is_selected
            if is_selected:
                self.selected_button = btn

    def clear_selection(self, *args) -> None:
        for widget in self._day_buttons:
            if widget.selected:
                widget.selected = False
        self.selected_button = None

    def select_date(self, selected_date: date, button: CDatePickerDayButton | None = None) -> None:
        picker = self._get_picker()
        if picker is None or selected_date is None:
            return
        if not picker.is_date_in_range(selected_date):
            return

        self.selected_date = selected_date
        picker.select_date(selected_date)


class CDatePickerMonthView(CGridLayout):
    picker = ObjectProperty(None, allownone=True)

    def __init__(self, **kwargs) -> None:
        self._month_buttons: list[CDatePickerOptionButton] = []
        super().__init__(**kwargs)
        self._build_grid()

    def _build_grid(self) -> None:
        if self._month_buttons:
            return
        for month_idx in range(1, 13):
            btn = CDatePickerOptionButton(
                text=calendar.month_abbr[month_idx],
                option_value=month_idx,
                role="Medium",
                callback_selection=self._on_pick_month,
            )
            self._month_buttons.append(btn)
            self.add_widget(btn)

    def _on_pick_month(self, month: int) -> None:
        if self.picker is not None:
            self.picker.select_month(month)

    def update_months(self, *args) -> None:
        if self.picker is None:
            return
        self._build_grid()
        year = _coerce_int(self.picker.current_year, self.picker.today.year)
        current_month = _coerce_int(self.picker.current_month, self.picker.today.month)
        today = self.picker.today

        for month_idx, btn in enumerate(self._month_buttons, start=1):
            in_range = self.picker.is_month_in_range(year, month_idx)
            is_selected = month_idx == current_month
            is_current = year == today.year and month_idx == today.month
            btn.is_current = is_current
            if btn.disabled != (not in_range):
                btn.disabled = not in_range
            if btn.selected != is_selected:
                btn.selected = is_selected


class CDatePickerYearView(CGridLayout):
    picker = ObjectProperty(None, allownone=True)

    def __init__(self, **kwargs) -> None:
        self._year_buttons: list[CDatePickerOptionButton] = []
        super().__init__(**kwargs)
        self._build_grid()

    def _build_grid(self) -> None:
        if self._year_buttons:
            return
        base_year = int(self.picker.year_page_start) if self.picker is not None else (date.today().year // 12) * 12
        for offset in range(12):
            year = base_year + offset
            btn = CDatePickerOptionButton(
                text=str(year),
                option_value=year,
                role="Medium",
                callback_selection=self._on_pick_year,
            )
            self._year_buttons.append(btn)
            self.add_widget(btn)

    def _on_pick_year(self, year: int) -> None:
        if self.picker is not None:
            self.picker.select_year(year)

    def update_years(self, *args) -> None:
        if self.picker is None:
            return
        self._build_grid()
        page_start = _coerce_int(self.picker.year_page_start, self.picker.today.year)
        current_year = _coerce_int(self.picker.current_year, self.picker.today.year)
        today = self.picker.today

        for offset, btn in enumerate(self._year_buttons):
            year = page_start + offset
            valid_calendar_year = MINYEAR <= year <= MAXYEAR
            in_range = valid_calendar_year and self.picker.is_year_in_range(year)
            year_text = str(year) if valid_calendar_year else ""
            if btn.text != year_text:
                btn.text = year_text
            btn.option_value = year if valid_calendar_year else 0
            btn.is_current = valid_calendar_year and year == today.year
            if btn.disabled != (not in_range):
                btn.disabled = not in_range
            is_selected = valid_calendar_year and year == current_year
            if btn.selected != is_selected:
                btn.selected = is_selected


class CDatePicker(CBoxLayout, ElevationBehavior):
    visibility = BooleanProperty(False, allownone=True)
    master = ObjectProperty(None, allownone=True)
    margin = NumericProperty(None, allownone=True)
    pointer = OptionProperty("Downward", options=["Upward", "Downward"])
    _pointer = OptionProperty("Downward", options=["Upward", "Downward"])

    today = ObjectProperty(date.today())
    current_month = NumericProperty(date.today().month)
    current_year = NumericProperty(date.today().year)
    month_name = StringProperty("")
    selected_date = ObjectProperty(None, allownone=True)
    min_date = ObjectProperty(None, allownone=True)
    max_date = ObjectProperty(None, allownone=True)

    view_mode = OptionProperty("days", options=["days", "months", "years"])
    year_page_start = NumericProperty((date.today().year // 12) * 12)
    year_range_label = StringProperty("")
    selected_date_label = StringProperty("Select a date")

    can_prev_month = BooleanProperty(True)
    can_next_month = BooleanProperty(True)
    can_prev = BooleanProperty(True)
    can_next = BooleanProperty(True)
    can_select_today = BooleanProperty(True)

    def __init__(self, **kwargs):
        self._updating = False
        self._bound_master = None
        self._calendar: CDatePickerCalendar | None = None
        self._days_view: Widget | None = None
        self._months_view: CDatePickerMonthView | None = None
        self._years_view: CDatePickerYearView | None = None
        self._has_kv_post = False
        super().__init__(**kwargs)
        self.bind(selected_date=self._sync_selected_date)
        self._sync_initial_state()

    def _sync_initial_state(self) -> None:
        self._updating = True
        try:
            y = _coerce_int(self.current_year, self.today.year)
            m = _coerce_int(self.current_month, self.today.month)
            y, m = self._clamp_year_month(y, m)
            self.current_year = y
            self.current_month = m
            self.month_name = calendar.month_name[m]
            self.year_page_start = self._page_start_for_year(y)
            self._update_selected_date_label()
            self._update_nav_states()
        finally:
            self._updating = False

    def on_kv_post(self, base_widget) -> None:
        super().on_kv_post(base_widget)
        self._has_kv_post = True
        self._days_view = self.ids.get("days_view")
        self._calendar = self.ids.get("cdatepickercalendar")
        if self._calendar is not None:
            self._calendar.picker = self

        header = self.ids.get("cdatepickerheader")
        if header is not None:
            header.picker = self

        self._months_view = CDatePickerMonthView(picker=self)
        self._years_view = CDatePickerYearView(picker=self)

        self._sync_initial_state()
        self._apply_view_mode()
        self._refresh_active_view()

    def _page_start_for_year(self, year: int) -> int:
        start = (year // 12) * 12
        return max(MINYEAR, min(MAXYEAR - 11, start))

    def _effective_bounds(self) -> tuple[date | None, date | None]:
        min_d = self.min_date
        max_d = self.max_date
        if min_d is not None and max_d is not None and min_d > max_d:
            return max_d, min_d
        return min_d, max_d

    def is_date_in_range(self, target: date) -> bool:
        min_d, max_d = self._effective_bounds()
        if min_d is not None and target < min_d:
            return False
        if max_d is not None and target > max_d:
            return False
        return True

    def is_month_in_range(self, year: int, month: int) -> bool:
        if not (MINYEAR <= year <= MAXYEAR and 1 <= month <= 12):
            return False
        min_d, max_d = self._effective_bounds()
        month_start, month_end = _month_bounds(year, month)
        if min_d is not None and month_end < min_d:
            return False
        if max_d is not None and month_start > max_d:
            return False
        return True

    def is_year_in_range(self, year: int) -> bool:
        if not (MINYEAR <= year <= MAXYEAR):
            return False
        min_d, max_d = self._effective_bounds()
        if min_d is not None and date(year, 12, 31) < min_d:
            return False
        if max_d is not None and date(year, 1, 1) > max_d:
            return False
        return True

    def _clamp_year_month(self, year: int, month: int) -> tuple[int, int]:
        year = max(MINYEAR, min(MAXYEAR, year))
        month = max(1, min(12, month))
        min_d, max_d = self._effective_bounds()
        ym = (year, month)
        if min_d is not None:
            min_ym = (min_d.year, min_d.month)
            if ym < min_ym:
                ym = min_ym
        if max_d is not None:
            max_ym = (max_d.year, max_d.month)
            if ym > max_ym:
                ym = max_ym
        return ym

    def _update_selected_date_label(self) -> None:
        if self.selected_date is not None:
            self.selected_date_label = self.selected_date.strftime("%b %d, %Y")
        else:
            self.selected_date_label = "Select a date"

    def _update_nav_states(self) -> None:
        y = max(MINYEAR, min(MAXYEAR, _coerce_int(self.current_year, self.today.year)))
        m = max(1, min(12, _coerce_int(self.current_month, self.today.month)))

        prev_y, prev_m = (y - 1, 12) if m == 1 else (y, m - 1)
        next_y, next_m = (y + 1, 1) if m == 12 else (y, m + 1)
        self.can_prev_month = self.is_month_in_range(prev_y, prev_m)
        self.can_next_month = self.is_month_in_range(next_y, next_m)
        self.can_select_today = self.is_date_in_range(self.today)

        page_start = _coerce_int(self.year_page_start, self._page_start_for_year(y))
        page_end = min(MAXYEAR, page_start + 11)
        self.year_range_label = f"{page_start} – {page_end}"

        if self.view_mode == "days":
            self.can_prev = self.can_prev_month
            self.can_next = self.can_next_month
        elif self.view_mode == "months":
            self.can_prev = self.is_year_in_range(y - 1)
            self.can_next = self.is_year_in_range(y + 1)
        else:
            prev_start = page_start - 12
            prev_end = prev_start + 11
            next_start = page_start + 12
            next_end = next_start + 11
            self.can_prev = prev_end >= MINYEAR and any(
                self.is_year_in_range(yr)
                for yr in range(max(MINYEAR, prev_start), prev_end + 1)
            )
            self.can_next = next_start <= MAXYEAR and any(
                self.is_year_in_range(yr)
                for yr in range(next_start, min(MAXYEAR, next_end) + 1)
            )

    def _apply_view_mode(self) -> None:
        header = self.ids.get("cdatepickerheader")
        if header is not None:
            header.set_view_mode(self.view_mode, self)
        container = self.ids.get("view_container")
        if container is None:
            return
        if self.view_mode == "days":
            target = self._days_view
        elif self.view_mode == "months":
            target = self._months_view
        else:
            target = self._years_view

        if target is None:
            return
        if target in container.children and len(container.children) == 1:
            return
        container.clear_widgets()
        container.add_widget(target)

    def _refresh_active_view(self, *args) -> None:
        if not self._has_kv_post:
            return
        self._update_nav_states()
        header = self.ids.get("cdatepickerheader")
        if header is not None:
            header.sync(self)
        if self.view_mode == "days" and self._calendar is not None:
            self._calendar.update_calendar()
        elif self.view_mode == "months" and self._months_view is not None:
            self._months_view.update_months()
        elif self.view_mode == "years" and self._years_view is not None:
            self._years_view.update_years()

    def _schedule_refresh(self) -> None:
        Clock.unschedule(self._refresh_active_view)
        Clock.schedule_once(self._refresh_active_view, 0)

    def on_current_month(self, instance, value) -> None:
        if self._updating:
            return
        self._updating = True
        try:
            y = _coerce_int(self.current_year, self.today.year)
            m = max(1, min(12, _coerce_int(value, self.today.month)))
            y, m = self._clamp_year_month(y, m)
            self.current_year = y
            self.current_month = m
            self.month_name = calendar.month_name[m]
        finally:
            self._updating = False
        self._schedule_refresh()

    def on_current_year(self, instance, value) -> None:
        if self._updating:
            return
        self._updating = True
        try:
            y = _coerce_int(value, self.today.year)
            m = _coerce_int(self.current_month, self.today.month)
            y, m = self._clamp_year_month(y, m)
            self.current_year = y
            self.current_month = m
            self.month_name = calendar.month_name[m]
            self.year_page_start = self._page_start_for_year(y)
        finally:
            self._updating = False
        self._schedule_refresh()

    def on_min_date(self, instance, value) -> None:
        if self._updating:
            return
        self._sync_initial_state()
        self._schedule_refresh()

    def on_max_date(self, instance, value) -> None:
        if self._updating:
            return
        self._sync_initial_state()
        self._schedule_refresh()

    def on_today(self, instance, value) -> None:
        if self._updating:
            return
        self._schedule_refresh()

    def _sync_selected_date(self, instance, value) -> None:
        self._update_selected_date_label()
        if self._calendar is not None and self._calendar.selected_date != value:
            self._calendar.selected_date = value
        if self._has_kv_post and self.view_mode == "days":
            self._schedule_refresh()

    def on_view_mode(self, instance, value: str) -> None:
        if value == "years":
            y = _coerce_int(self.current_year, self.today.year)
            self.year_page_start = self._page_start_for_year(y)
        if self._has_kv_post:
            self._apply_view_mode()
            self._refresh_active_view()

    def on_year_page_start(self, instance, value) -> None:
        if self._updating:
            return
        if self._has_kv_post and self.view_mode == "years":
            self._refresh_active_view()
        else:
            self._update_nav_states()

    def toggle_month_view(self, *args) -> None:
        self.view_mode = "days" if self.view_mode == "months" else "months"

    def toggle_year_view(self, *args) -> None:
        self.view_mode = "days" if self.view_mode == "years" else "years"

    def select_month(self, month: int) -> None:
        year = _coerce_int(self.current_year, self.today.year)
        if not self.is_month_in_range(year, month):
            return
        self._updating = True
        try:
            self.current_month = month
            self.month_name = calendar.month_name[month]
        finally:
            self._updating = False
        self.view_mode = "days"
        self._refresh_active_view()

    def select_year(self, year: int) -> None:
        if not self.is_year_in_range(year):
            return
        m = _coerce_int(self.current_month, self.today.month)
        clamped_y, clamped_m = self._clamp_year_month(year, m)
        self._updating = True
        try:
            self.current_year = clamped_y
            self.current_month = clamped_m
            self.month_name = calendar.month_name[clamped_m]
            self.year_page_start = self._page_start_for_year(clamped_y)
        finally:
            self._updating = False
        self.view_mode = "days"
        self._refresh_active_view()

    def select_date(self, target: date) -> None:
        if target is None or not self.is_date_in_range(target):
            return
        self._updating = True
        try:
            self.current_year = target.year
            self.current_month = target.month
            self.month_name = calendar.month_name[target.month]
            self.year_page_start = self._page_start_for_year(target.year)
        finally:
            self._updating = False
        if self.view_mode != "days":
            self.view_mode = "days"
        if self.selected_date != target:
            self.selected_date = target
        else:
            self._refresh_active_view()

    def go_to_today(self, *args) -> None:
        if not self.is_date_in_range(self.today):
            return
        self.select_date(self.today)

    def nav_prev(self, *args) -> None:
        if self.view_mode == "days":
            self.month_prev()
        elif self.view_mode == "months":
            self.year_prev()
        else:
            self.year_page_prev()

    def nav_next(self, *args) -> None:
        if self.view_mode == "days":
            self.month_next()
        elif self.view_mode == "months":
            self.year_next()
        else:
            self.year_page_next()

    def month_prev(self, *args) -> None:
        y = _coerce_int(self.current_year, self.today.year)
        m = _coerce_int(self.current_month, self.today.month)
        prev_y, prev_m = (y - 1, 12) if m == 1 else (y, m - 1)
        if not self.is_month_in_range(prev_y, prev_m):
            self._update_nav_states()
            return
        self._updating = True
        try:
            self.current_year = prev_y
            self.current_month = prev_m
            self.month_name = calendar.month_name[prev_m]
            self.year_page_start = self._page_start_for_year(prev_y)
        finally:
            self._updating = False
        self._refresh_active_view()

    def month_next(self, *args) -> None:
        y = _coerce_int(self.current_year, self.today.year)
        m = _coerce_int(self.current_month, self.today.month)
        next_y, next_m = (y + 1, 1) if m == 12 else (y, m + 1)
        if not self.is_month_in_range(next_y, next_m):
            self._update_nav_states()
            return
        self._updating = True
        try:
            self.current_year = next_y
            self.current_month = next_m
            self.month_name = calendar.month_name[next_m]
            self.year_page_start = self._page_start_for_year(next_y)
        finally:
            self._updating = False
        self._refresh_active_view()

    def year_prev(self, *args) -> None:
        y = _coerce_int(self.current_year, self.today.year) - 1
        if not self.is_year_in_range(y):
            self._update_nav_states()
            return
        m = _coerce_int(self.current_month, self.today.month)
        clamped_y, clamped_m = self._clamp_year_month(y, m)
        self._updating = True
        try:
            self.current_year = clamped_y
            self.current_month = clamped_m
            self.month_name = calendar.month_name[clamped_m]
            self.year_page_start = self._page_start_for_year(clamped_y)
        finally:
            self._updating = False
        self._refresh_active_view()

    def year_next(self, *args) -> None:
        y = _coerce_int(self.current_year, self.today.year) + 1
        if not self.is_year_in_range(y):
            self._update_nav_states()
            return
        m = _coerce_int(self.current_month, self.today.month)
        clamped_y, clamped_m = self._clamp_year_month(y, m)
        self._updating = True
        try:
            self.current_year = clamped_y
            self.current_month = clamped_m
            self.month_name = calendar.month_name[clamped_m]
            self.year_page_start = self._page_start_for_year(clamped_y)
        finally:
            self._updating = False
        self._refresh_active_view()

    def year_page_prev(self, *args) -> None:
        prev_start = _coerce_int(self.year_page_start, self._page_start_for_year(int(self.current_year))) - 12
        prev_end = prev_start + 11
        if prev_end < MINYEAR or not any(
            self.is_year_in_range(yr)
            for yr in range(max(MINYEAR, prev_start), prev_end + 1)
        ):
            self._update_nav_states()
            return
        self.year_page_start = max(MINYEAR, prev_start)

    def year_page_next(self, *args) -> None:
        next_start = _coerce_int(self.year_page_start, self._page_start_for_year(int(self.current_year))) + 12
        next_end = next_start + 11
        if next_start > MAXYEAR or not any(
            self.is_year_in_range(yr)
            for yr in range(next_start, min(MAXYEAR, next_end) + 1)
        ):
            self._update_nav_states()
            return
        self.year_page_start = min(MAXYEAR - 11, next_start)

    def on_master(self, *args) -> None:
        if self._bound_master is not None:
            self._bound_master.unbind(pos=self._reposition, size=self._reposition)
            self._bound_master = None
        if self.visibility and self.master is not None and DEVICE_TYPE == "desktop":
            self._bound_master = self.master
            self.master.bind(pos=self._reposition, size=self._reposition)
            Clock.schedule_once(self._reposition, 0)

    def _reposition(self, *args) -> None:
        if self.visibility and self.master is not None and DEVICE_TYPE == "desktop":
            self.update_pos(self.master)

    def update_pos(self, instance: Widget | None = None, *args) -> None:
        target = instance or self.master
        if target is None or not target.get_root_window():
            return

        margin = dp(8) if self.margin is None else self.margin
        gap = dp(8)
        ox, oy = (0, 0) if isinstance(target, RelativeLayout) else target.pos
        mx1, my1 = target.to_window(ox, oy)
        mx2, my2 = target.to_window(ox + target.width, oy + target.height)
        m_center_x = (mx1 + mx2) / 2
        m_bottom = min(my1, my2)
        m_top = max(my1, my2)

        pos_x = m_center_x - self.width / 2
        max_x = max(margin, Window.width - self.width - margin)
        pos_x = max(margin, min(pos_x, max_x))

        space_above = Window.height - m_top - margin - gap
        space_below = m_bottom - margin - gap

        if self.pointer == "Downward":
            if space_above >= self.height:
                self._pointer = "Downward"
                pos_y = m_top + gap
            elif space_below >= self.height:
                self._pointer = "Upward"
                pos_y = m_bottom - self.height - gap
            elif space_below >= space_above:
                self._pointer = "Upward"
                pos_y = m_bottom - self.height - gap
            else:
                self._pointer = "Downward"
                pos_y = m_top + gap
        else:
            if space_below >= self.height:
                self._pointer = "Upward"
                pos_y = m_bottom - self.height - gap
            elif space_above >= self.height:
                self._pointer = "Downward"
                pos_y = m_top + gap
            elif space_above >= space_below:
                self._pointer = "Downward"
                pos_y = m_top + gap
            else:
                self._pointer = "Upward"
                pos_y = m_bottom - self.height - gap

        max_y = max(margin, Window.height - self.height - margin)
        pos_y = max(margin, min(pos_y, max_y))
        self.pos = (pos_x, pos_y)

    def _point_in_master(self, pos: tuple[float, float]) -> bool:
        if self.master is None or not self.master.get_root_window():
            return False
        ox, oy = (0, 0) if isinstance(self.master, RelativeLayout) else self.master.pos
        x1, y1 = self.master.to_window(ox, oy)
        x2, y2 = self.master.to_window(ox + self.master.width, oy + self.master.height)
        return min(x1, x2) <= pos[0] <= max(x1, x2) and min(y1, y2) <= pos[1] <= max(y1, y2)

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

    def on_touch_up(self, touch):
        if not self.visibility:
            return super().on_touch_up(touch)
        if not self.collide_point(*touch.pos) and not self._point_in_master(touch.pos):
            return True
        if self.collide_point(*touch.pos):
            super().on_touch_up(touch)
            return True
        return super().on_touch_up(touch)

    def on_touch_move(self, touch):
        if not self.visibility:
            return super().on_touch_move(touch)
        if not self.collide_point(*touch.pos) and not self._point_in_master(touch.pos):
            return True
        return super().on_touch_move(touch)

    def on_visibility(self, *args) -> None:
        if self.visibility:
            self.view_mode = "days"
        Clock.unschedule(self.set_visibility)
        Clock.schedule_once(self.set_visibility, 0)

    def _unbind_listeners(self) -> None:
        if self._bound_master is not None:
            self._bound_master.unbind(pos=self._reposition, size=self._reposition)
            self._bound_master = None
        Window.unbind(on_resize=self._reposition)

    def set_visibility(self, *args) -> None:
        if self.visibility:
            self._updating = True
            try:
                if self.selected_date is not None and self.is_date_in_range(self.selected_date):
                    y, m = self.selected_date.year, self.selected_date.month
                else:
                    y, m = self._clamp_year_month(
                        _coerce_int(self.current_year, self.today.year),
                        _coerce_int(self.current_month, self.today.month),
                    )
                self.current_year = y
                self.current_month = m
                self.month_name = calendar.month_name[m]
                self.year_page_start = self._page_start_for_year(y)
            finally:
                self._updating = False
            self._apply_view_mode()
            self._refresh_active_view()

            if self.parent is None:
                Window.add_widget(self)
            if DEVICE_TYPE == "desktop":
                if self.master is not None:
                    self._unbind_listeners()
                    self._bound_master = self.master
                    self.master.bind(pos=self._reposition, size=self._reposition)
                    Window.bind(on_resize=self._reposition)
                    self.update_pos(self.master)
                    Clock.schedule_once(self._reposition, 0)
            else:
                self.pos_hint = {"center_x": 0.5, "center_y": 0.5}
        else:
            self._unbind_listeners()
            if self.parent is Window:
                Window.remove_widget(self)
