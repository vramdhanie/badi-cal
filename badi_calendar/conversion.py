"""Gregorian <-> Badí' date conversion engine.

All internal representation uses Gregorian dates. Badí' dates are derived
via the conversion functions in this module.
"""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Optional

# Gregorian year in which Badí' year 1 begins (at Naw-Rúz 1844).
BADI_EPOCH = 1844

BADI_MONTHS = [
    "Bahá", "Jalál", "Jamál", "'Aẓamat", "Núr",
    "Raḥmat", "Kalimát", "Kamál", "Asmá'", "'Izzat",
    "Mashíyyat", "'Ilm", "Qudrat", "Qawl", "Masá'il",
    "Sharaf", "Sulṭán", "Mulk", "'Alá'",
]

BADI_MONTH_MEANINGS = [
    "Splendour", "Glory", "Beauty", "Grandeur", "Light",
    "Mercy", "Words", "Perfection", "Names", "Might",
    "Will", "Knowledge", "Power", "Speech", "Questions",
    "Honour", "Sovereignty", "Dominion", "Loftiness",
]

# Post-2015 reform: Naw-Rúz determined by vernal equinox in Tehran.
# This set contains Gregorian years where Naw-Rúz falls on March 21
# (equinox occurs after sunset in Tehran on March 20).
# All other years >= 2015 default to March 20.
# Pre-2015: Naw-Rúz was fixed at March 21.
# Source: computed from astronomical equinox times vs Tehran sunset.
# Verify against official Bahá'í World Centre tables for precision.
_NAWRUZ_MARCH_21: frozenset[int] = frozenset({
    2015, 2018, 2019, 2022, 2023,
    2027, 2031, 2035, 2039, 2043, 2047,
    2051, 2055, 2059, 2063,
})

DAYS_PER_MONTH = 19
MONTHS_PER_YEAR = 19
REGULAR_DAYS = DAYS_PER_MONTH * MONTHS_PER_YEAR  # 361


@dataclass(frozen=True)
class BadiDate:
    """A date in the Badí' calendar system."""

    year: int
    month: int  # 1-19 for regular months, 0 for Ayyám-i-Há
    day: int  # 1-19 for regular months, 1-4/5 for Ayyám-i-Há
    is_intercalary: bool = False

    @property
    def month_name(self) -> str:
        if self.is_intercalary or self.month == 0:
            return "Ayyám-i-Há"
        return BADI_MONTHS[self.month - 1]

    @property
    def month_meaning(self) -> Optional[str]:
        if self.is_intercalary or self.month == 0:
            return None
        return BADI_MONTH_MEANINGS[self.month - 1]


def get_nawruz(gregorian_year: int) -> date:
    """Get the Naw-Rúz (new year) date for a given Gregorian year."""
    if gregorian_year < 2015:
        return date(gregorian_year, 3, 21)
    if gregorian_year in _NAWRUZ_MARCH_21:
        return date(gregorian_year, 3, 21)
    return date(gregorian_year, 3, 20)


def nawruz_for_badi_year(badi_year: int) -> date:
    """Get the Gregorian date of Naw-Rúz for a given Badí' year."""
    return get_nawruz(badi_year + BADI_EPOCH - 1)


def intercalary_days(badi_year: int) -> int:
    """Number of Ayyám-i-Há days for a given Badí' year (4 or 5)."""
    start = nawruz_for_badi_year(badi_year)
    end = nawruz_for_badi_year(badi_year + 1)
    return (end - start).days - REGULAR_DAYS


def gregorian_to_badi(greg_date: date) -> BadiDate:
    """Convert a Gregorian date to a Badí' date."""
    nawruz_this_year = get_nawruz(greg_date.year)

    if greg_date >= nawruz_this_year:
        badi_year = greg_date.year - BADI_EPOCH + 1
        nawruz = nawruz_this_year
    else:
        badi_year = greg_date.year - BADI_EPOCH
        nawruz = get_nawruz(greg_date.year - 1)

    day_of_year = (greg_date - nawruz).days + 1  # 1-indexed

    # First 18 months (days 1–342)
    if day_of_year <= 18 * DAYS_PER_MONTH:
        month = (day_of_year - 1) // DAYS_PER_MONTH + 1
        day = (day_of_year - 1) % DAYS_PER_MONTH + 1
        return BadiDate(year=badi_year, month=month, day=day)

    # Ayyám-i-Há (intercalary days after month 18)
    ha_days = intercalary_days(badi_year)
    intercalary_end = 18 * DAYS_PER_MONTH + ha_days

    if day_of_year <= intercalary_end:
        day = day_of_year - 18 * DAYS_PER_MONTH
        return BadiDate(year=badi_year, month=0, day=day, is_intercalary=True)

    # Month 19 ('Alá')
    day = day_of_year - intercalary_end
    return BadiDate(year=badi_year, month=19, day=day)


def badi_to_gregorian(badi_date: BadiDate) -> date:
    """Convert a Badí' date to a Gregorian date."""
    nawruz = nawruz_for_badi_year(badi_date.year)

    if badi_date.is_intercalary or badi_date.month == 0:
        day_of_year = 18 * DAYS_PER_MONTH + badi_date.day
    elif badi_date.month <= 18:
        day_of_year = (badi_date.month - 1) * DAYS_PER_MONTH + badi_date.day
    else:
        ha_days = intercalary_days(badi_date.year)
        day_of_year = 18 * DAYS_PER_MONTH + ha_days + badi_date.day

    return nawruz + timedelta(days=day_of_year - 1)
