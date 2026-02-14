"""Tests for the Badí' date conversion engine."""

from datetime import date, timedelta

from badi_calendar.conversion import (
    BadiDate,
    badi_to_gregorian,
    gregorian_to_badi,
    intercalary_days,
    nawruz_for_badi_year,
    get_nawruz,
    BADI_EPOCH,
)


# --- Naw-Rúz table ---

def test_nawruz_year_1():
    assert nawruz_for_badi_year(1) == date(1844, 3, 21)


def test_nawruz_pre_2015_always_march_21():
    for y in [1844, 1900, 1950, 2000, 2014]:
        assert get_nawruz(y) == date(y, 3, 21)


def test_nawruz_year_182():
    assert nawruz_for_badi_year(182) == date(2025, 3, 20)


def test_nawruz_year_175():
    # 2018 is in the March 21 set
    assert nawruz_for_badi_year(175) == date(2018, 3, 21)


# --- Basic conversions ---

def test_nawruz_is_day_1_month_1():
    bd = gregorian_to_badi(date(2025, 3, 20))
    assert bd == BadiDate(year=182, month=1, day=1)


def test_day_after_nawruz():
    bd = gregorian_to_badi(date(2025, 3, 21))
    assert bd == BadiDate(year=182, month=1, day=2)


def test_last_day_month_1():
    # Month 1 has 19 days: March 20 to April 7
    bd = gregorian_to_badi(date(2025, 4, 7))
    assert bd == BadiDate(year=182, month=1, day=19)


def test_first_day_month_2():
    bd = gregorian_to_badi(date(2025, 4, 8))
    assert bd == BadiDate(year=182, month=2, day=1)


# --- Intercalary days ---

def test_intercalary_days_non_leap():
    # Year 182: Mar 20 2025 -> Mar 20 2026 = 365 days, ha = 365 - 361 = 4
    assert intercalary_days(182) == 4


def test_intercalary_days_leap():
    # Year 174: Mar 20 2017 -> Mar 21 2018 = 366 days, ha = 366 - 361 = 5
    assert intercalary_days(174) == 5


def test_first_intercalary_day():
    # Month 18 has 19 days, starts at day 324 (month 17 ends at day 323).
    # Wait, month 18 = days 324-342. Day 343 = first Ayyám-i-Há.
    # Naw-Rúz 182 = 2025-03-20. Day 343 = 2025-03-20 + 342 = 2026-02-25.
    bd = gregorian_to_badi(date(2026, 2, 25))
    assert bd == BadiDate(year=182, month=0, day=1, is_intercalary=True)


def test_last_intercalary_day_non_leap():
    # 4 intercalary days for year 182: Feb 25-28, 2026
    bd = gregorian_to_badi(date(2026, 2, 28))
    assert bd == BadiDate(year=182, month=0, day=4, is_intercalary=True)


def test_first_day_month_19():
    # After 4 Ayyám-i-Há days, month 19 starts March 1
    bd = gregorian_to_badi(date(2026, 3, 1))
    assert bd == BadiDate(year=182, month=19, day=1)


def test_last_day_of_year():
    # Day before Naw-Rúz 183 = last day of year 182 = month 19 day 19
    nawruz_183 = nawruz_for_badi_year(183)
    last_day = nawruz_183 - timedelta(days=1)
    bd = gregorian_to_badi(last_day)
    assert bd.year == 182
    assert bd.month == 19
    assert bd.day == 19


# --- Date before Naw-Rúz ---

def test_date_before_nawruz_same_gregorian_year():
    # Jan 1, 2026 is in Badí' year 182 (which started Mar 20 2025)
    bd = gregorian_to_badi(date(2026, 1, 1))
    assert bd.year == 182


# --- Roundtrip ---

def test_roundtrip_regular_dates():
    test_dates = [
        date(2025, 3, 20),   # Naw-Rúz
        date(2025, 6, 15),   # mid-year
        date(2025, 12, 25),  # late year
        date(2026, 2, 13),   # near end of year
        date(2026, 2, 25),   # Ayyám-i-Há
        date(2026, 3, 1),    # month 19
        date(2026, 3, 19),   # last day of year
    ]
    for d in test_dates:
        bd = gregorian_to_badi(d)
        assert badi_to_gregorian(bd) == d, f"Roundtrip failed for {d} -> {bd}"


def test_roundtrip_full_year():
    """Every day of Badí' year 182 roundtrips correctly."""
    start = nawruz_for_badi_year(182)
    end = nawruz_for_badi_year(183)
    d = start
    while d < end:
        bd = gregorian_to_badi(d)
        assert badi_to_gregorian(bd) == d, f"Roundtrip failed: {d} -> {bd}"
        d += timedelta(days=1)


# --- Edge: leap year intercalary ---

def test_leap_year_5_intercalary_days():
    # Year 174: Naw-Rúz 2017-03-20 -> Naw-Rúz 2018-03-21 = 366 days
    # 5 Ayyám-i-Há days: Feb 25 - Mar 1, 2018
    bd = gregorian_to_badi(date(2018, 3, 1))
    assert bd == BadiDate(year=174, month=0, day=5, is_intercalary=True)

    bd = gregorian_to_badi(date(2018, 3, 2))
    assert bd == BadiDate(year=174, month=19, day=1)
