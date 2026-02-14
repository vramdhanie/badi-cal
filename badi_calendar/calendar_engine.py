"""Calendar computation: month/year day listings."""

from datetime import date

from .conversion import (
    BadiDate,
    badi_to_gregorian,
    gregorian_to_badi,
    intercalary_days,
    BADI_MONTHS,
    DAYS_PER_MONTH,
)


def get_month_days(badi_year: int, badi_month: int) -> list[tuple[BadiDate, date]]:
    """Return all days in a Badí' month as (BadiDate, Gregorian date) pairs.

    badi_month: 1-19 for regular months, 0 for Ayyám-i-Há.
    """
    if badi_month == 0:
        num_days = intercalary_days(badi_year)
        return [
            (bd := BadiDate(badi_year, 0, d, is_intercalary=True), badi_to_gregorian(bd))
            for d in range(1, num_days + 1)
        ]

    return [
        (bd := BadiDate(badi_year, badi_month, d), badi_to_gregorian(bd))
        for d in range(1, DAYS_PER_MONTH + 1)
    ]


def get_year_months(badi_year: int) -> list[tuple[str, int, list[tuple[BadiDate, date]]]]:
    """Return all months for a year: (month_name, month_number, days)."""
    months: list[tuple[str, int, list[tuple[BadiDate, date]]]] = []

    for m in range(1, 19):
        months.append((BADI_MONTHS[m - 1], m, get_month_days(badi_year, m)))

    months.append(("Ayyám-i-Há", 0, get_month_days(badi_year, 0)))
    months.append((BADI_MONTHS[18], 19, get_month_days(badi_year, 19)))

    return months


def get_current_badi_date() -> BadiDate:
    """Return today's date as a BadiDate."""
    return gregorian_to_badi(date.today())
