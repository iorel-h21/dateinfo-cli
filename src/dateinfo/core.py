'''Date parsing and reporting helpers for the dateinfo command.'''
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Iterable

MAX_RANGE = 366


@dataclass(frozen=True)
class DateInfo:
    value: date
    weekday: str
    iso_year: int
    iso_week: int
    iso_weekday: int
    day_of_year: int

    @property
    def iso_label(self) -> str:
        return f'{self.iso_year}-W{self.iso_week:02d}'

    def as_dict(self) -> dict[str, object]:
        return {
            'value': self.value.isoformat(),
            'weekday': self.weekday,
            'iso_year': self.iso_year,
            'iso_week': self.iso_week,
            'iso_weekday': self.iso_weekday,
            'day_of_year': self.day_of_year,
        }


def parse_iso_date(text: str) -> date:
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise ValueError(f'invalid date {text!r}; expected YYYY-MM-DD') from exc


def build_info(day: date) -> DateInfo:
    iso = day.isocalendar()
    return DateInfo(
        value=day,
        weekday=day.strftime('%A'),
        iso_year=iso.year,
        iso_week=iso.week,
        iso_weekday=iso.weekday,
        day_of_year=day.timetuple().tm_yday,
    )


def iter_dates(start: date, days: int) -> Iterable[date]:
    if days < 1:
        raise ValueError('range must be at least 1 day')
    if days > MAX_RANGE:
        raise ValueError(f'range must be {MAX_RANGE} days or fewer')
    for offset in range(days):
        yield start + timedelta(days=offset)


def collect(start: date, days: int) -> list[DateInfo]:
    return [build_info(day) for day in iter_dates(start, days)]


def format_row(info: DateInfo) -> str:
    return (
        f'{info.value.isoformat()}  '
        f'{info.weekday:<9}  '
        f'ISO {info.iso_label}  '
        f'day {info.day_of_year:03d}'
    )
