"""CLI argument parsing and dispatch."""

import argparse
import sys
from datetime import date

from .calendar_engine import get_month_days, get_year_months
from .conversion import gregorian_to_badi, badi_to_gregorian, BadiDate
from .events import add_event, load_events
from .renderer import render_month, render_year


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="badi-cal",
        description="Display the Badí' (Bahá'í) calendar.",
    )
    parser.add_argument(
        "year",
        nargs="?",
        type=int,
        help="Badí' year (e.g. 182)",
    )
    parser.add_argument(
        "month",
        nargs="?",
        type=int,
        help="Badí' month 1-19, or 0 for Ayyám-i-Há",
    )
    parser.add_argument(
        "--today", "-t",
        action="store_true",
        help="Print today's Badí' date",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI color output",
    )
    parser.add_argument(
        "--add-event",
        metavar="TITLE",
        help="Add event (requires --date YYYY-MM-DD)",
    )
    parser.add_argument(
        "--date",
        metavar="YYYY-MM-DD",
        help="Gregorian date for --add-event",
    )
    parser.add_argument(
        "--gregorian",
        metavar="YYYY-MM-DD",
        help="Show Badí' date for a given Gregorian date",
    )
    return parser.parse_args(argv)


def run(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    today = date.today()
    use_color = not args.no_color

    # --- Add event mode ---
    if args.add_event:
        if not args.date:
            print("Error: --date YYYY-MM-DD required with --add-event", file=sys.stderr)
            sys.exit(1)
        try:
            greg_date = date.fromisoformat(args.date)
        except ValueError:
            print(f"Error: invalid date: {args.date}", file=sys.stderr)
            sys.exit(1)
        add_event(greg_date, args.add_event)
        bd = gregorian_to_badi(greg_date)
        print(f"Added: \"{args.add_event}\" on {greg_date.isoformat()} ({bd.day} {bd.month_name} {bd.year} B.E.)")
        return

    # --- Gregorian lookup ---
    if args.gregorian:
        try:
            greg_date = date.fromisoformat(args.gregorian)
        except ValueError:
            print(f"Error: invalid date: {args.gregorian}", file=sys.stderr)
            sys.exit(1)
        bd = gregorian_to_badi(greg_date)
        print(f"{greg_date.isoformat()} = {bd.day} {bd.month_name} {bd.year} B.E.")
        if bd.month_meaning:
            print(f"  {bd.month_name} means \"{bd.month_meaning}\"")
        return

    # --- Show today ---
    if args.today:
        bd = gregorian_to_badi(today)
        print(f"Today:  {today.isoformat()}")
        print(f"Badí':  {bd.day} {bd.month_name}, {bd.year} B.E.")
        if bd.month_meaning:
            print(f"        ({bd.month_meaning})")
        return

    # --- Calendar display ---
    events_data = load_events()
    current = gregorian_to_badi(today)

    if args.year is None:
        # Show current month
        badi_year = current.year
        badi_month = 0 if current.is_intercalary else current.month
        days = get_month_days(badi_year, badi_month)
        print(render_month(badi_year, badi_month, days, today, use_color, events_data))

    elif args.month is None:
        # Show full year
        badi_year = args.year
        months_data = get_year_months(badi_year)
        print(render_year(badi_year, months_data, today, use_color, events_data))

    else:
        # Show specific month
        badi_year = args.year
        badi_month = args.month
        if badi_month < 0 or badi_month > 19:
            print("Error: month must be 0-19 (0 = Ayyám-i-Há)", file=sys.stderr)
            sys.exit(1)
        days = get_month_days(badi_year, badi_month)
        print(render_month(badi_year, badi_month, days, today, use_color, events_data))
