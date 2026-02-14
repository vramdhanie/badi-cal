"""Tests for calendar rendering."""

from datetime import date

from badi_calendar.calendar_engine import get_month_days
from badi_calendar.renderer import render_month


def test_render_month_contains_title():
    days = get_month_days(182, 1)
    output = render_month(182, 1, days, use_color=False)
    assert "Bahá" in output
    assert "Splendour" in output
    assert "Month 1" in output
    assert "182 B.E." in output


def test_render_month_contains_weekday_header():
    days = get_month_days(182, 1)
    output = render_month(182, 1, days, use_color=False)
    assert "Su" in output
    assert "Sa" in output


def test_render_month_contains_all_days():
    days = get_month_days(182, 1)
    output = render_month(182, 1, days, use_color=False)
    for d in range(1, 20):
        assert str(d) in output


def test_render_month_contains_gregorian():
    days = get_month_days(182, 1)
    output = render_month(182, 1, days, use_color=False)
    # First of month shows month name
    assert "1 Apr" in output
    # Other days show only the day number (no month)
    assert "20" in output  # March 20 (Naw-Rúz), day number only
    assert "7" in output   # April 7, day number only


def test_render_ayyam_i_ha():
    days = get_month_days(182, 0)
    output = render_month(182, 0, days, use_color=False)
    assert "Ayyám-i-Há" in output
    assert "182 B.E." in output


def test_render_with_events():
    days = get_month_days(182, 1)
    events = {"2025-03-20": [{"title": "Naw-Rúz Festival"}]}
    output = render_month(182, 1, days, use_color=False, events_data=events)
    assert "Naw-Rúz Festival" in output
