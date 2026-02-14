"""Terminal rendering for Badí' calendar output."""

import sys
from datetime import date

from .conversion import BADI_MONTHS, BADI_MONTH_MEANINGS, BadiDate
from .events import get_events_for_date

# Layout constants
CELL_W = 6  # Width of each day cell
GAP = " "  # Separator between cells
WEEKDAYS = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
ROW_W = CELL_W * 7 + len(GAP) * 6  # 48

# ANSI codes
BOLD = "\033[1m"
REVERSE = "\033[7m"
DIM = "\033[90m"  # dark gray
RESET = "\033[0m"


def _color_supported() -> bool:
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


def _highlight(text: str) -> str:
    return f"{REVERSE}{text}{RESET}"


def _bold(text: str) -> str:
    return f"{BOLD}{text}{RESET}"


def _dim(text: str) -> str:
    return f"{DIM}{text}{RESET}"


def _greg_str(gd: date) -> str:
    """Format a Gregorian date compactly.

    First of the month: '1 Mar', '1 Apr', etc.
    Other days: just the day number, no leading zero.
    """
    if gd.day == 1:
        return f"{gd.day} {gd.strftime('%b')}"
    return str(gd.day)


def render_month(
    badi_year: int,
    badi_month: int,
    days: list[tuple[BadiDate, date]],
    today: date | None = None,
    use_color: bool = True,
    events_data: dict | None = None,
) -> str:
    """Render a single Badí' month as a terminal string.

    Output format (two lines per week row):
      - Line 1: Badí' day numbers aligned to weekday columns
      - Line 2: Gregorian dates (DDMon) aligned below
    """
    if not days:
        return ""

    use_color = use_color and _color_supported()

    # Build title
    if badi_month == 0:
        title = f"Ayyám-i-Há · {badi_year} B.E."
    else:
        name = BADI_MONTHS[badi_month - 1]
        meaning = BADI_MONTH_MEANINGS[badi_month - 1]
        title = f"{name} ({meaning}) · Month {badi_month} · {badi_year} B.E."

    lines: list[str] = []

    if use_color:
        lines.append(_bold(title.center(ROW_W)))
    else:
        lines.append(title.center(ROW_W))
    lines.append("")

    # Weekday header
    header = GAP.join(d.rjust(CELL_W) for d in WEEKDAYS)
    if use_color:
        header = _bold(header)
    lines.append(header)

    # Determine weekday of first day: Sunday=0 .. Saturday=6
    first_greg = days[0][1]
    first_weekday = (first_greg.weekday() + 1) % 7

    # Pad beginning with None for alignment
    padded: list[tuple[BadiDate, date] | None] = [None] * first_weekday + list(days)

    # Render week rows
    for week_start in range(0, len(padded), 7):
        week = padded[week_start : week_start + 7]

        day_cells: list[str] = []
        greg_cells: list[str] = []
        event_lines: list[str] = []

        for item in week:
            if item is None:
                day_cells.append(" " * CELL_W)
                greg_cells.append(" " * CELL_W)
                continue

            bd, gd = item
            is_today = today is not None and gd == today

            day_s = str(bd.day).rjust(CELL_W)
            greg_s = _greg_str(gd).rjust(CELL_W)

            if is_today and use_color:
                day_s = _highlight(day_s)
                greg_s = _highlight(greg_s)
            elif use_color:
                greg_s = _dim(greg_s)

            day_cells.append(day_s)
            greg_cells.append(greg_s)

            if events_data is not None:
                for ev in get_events_for_date(gd, events_data):
                    event_lines.append(f"  {bd.day}: {ev.get('title', '')}")

        # Pad to 7 cells if last week is short
        while len(day_cells) < 7:
            day_cells.append(" " * CELL_W)
            greg_cells.append(" " * CELL_W)

        lines.append(GAP.join(day_cells))
        lines.append(GAP.join(greg_cells))

        for el in event_lines:
            lines.append(el)

    return "\n".join(lines)


def render_year(
    badi_year: int,
    months_data: list[tuple[str, int, list[tuple[BadiDate, date]]]],
    today: date | None = None,
    use_color: bool = True,
    events_data: dict | None = None,
) -> str:
    """Render all months of a Badí' year."""
    divider = f"─── Badí' Year {badi_year} B.E. ───"

    sections: list[str] = []
    if use_color:
        sections.append(_bold(divider.center(ROW_W)))
    else:
        sections.append(divider.center(ROW_W))
    sections.append("")

    for _name, month_num, days in months_data:
        section = render_month(
            badi_year, month_num, days, today, use_color, events_data
        )
        sections.append(section)
        sections.append("")

    return "\n".join(sections)
