# badi-cal

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-24%20passed-brightgreen?logo=pytest&logoColor=white)](#tests)
[![Code Style](https://img.shields.io/badge/code%20style-clean-black)](#)
[![No Dependencies](https://img.shields.io/badge/dependencies-none-lightgrey)](#)

A Unix `cal`-style command line tool for the **Badí' (Bahá'í) calendar**. Displays monthly and yearly calendar grids with Badí' day numbers, corresponding Gregorian dates, today highlighting, and local event storage.

```
     Bahá (Splendour) · Month 1 · 182 B.E.

    Su     Mo     Tu     We     Th     Fr     Sa
                                 1      2      3
                                20     21     22
     4      5      6      7      8      9     10
    23     24     25     26     27     28     29
    11     12     13     14     15     16     17
    30     31  1 Apr      2      3      4      5
    18     19
     6      7
```

---

## Overview

The Badí' calendar consists of **19 months of 19 days** (361 days), plus **intercalary days** (Ayyám-i-Há) inserted between month 18 and month 19. The year begins at **Naw-Rúz** (the vernal equinox), typically March 20 or 21.

`badi-cal` renders this calendar system in your terminal with:

- Monthly grids aligned to weekday columns, just like `cal`
- Gregorian dates shown below each Badí' day (month name shown only on the 1st of each Gregorian month)
- Color highlighting for today's date
- Faint Gregorian dates so Badí' days stand out
- Local event storage tied to Gregorian dates
- Gregorian-to-Badí' date conversion

---

## Requirements

- **Python 3.10** or later
- **No external dependencies** — uses only the Python standard library
- [uv](https://docs.astral.sh/uv/) (recommended) or pip for installation

---

## Installation

### With uv (recommended)

Install globally as a CLI tool:

```bash
uv tool install git+https://github.com/vramdhanie/BadiCal.git
```

Or from a local clone:

```bash
git clone https://github.com/vramdhanie/BadiCal.git
cd BadiCal
uv tool install .
```

The `badi-cal` command is now available system-wide.

### With pip

```bash
git clone https://github.com/vramdhanie/BadiCal.git
cd BadiCal
pip install .
```

### Development install

```bash
git clone https://github.com/vramdhanie/BadiCal.git
cd BadiCal
uv venv
source .venv/bin/activate
uv pip install -e .
```

### Run without installing

```bash
git clone https://github.com/vramdhanie/BadiCal.git
cd BadiCal
python -m badi_calendar
```

---

## Usage

### Show the current Badí' month

```bash
badi-cal
```

Displays the month you're currently in, with today highlighted.

### Show today's Badí' date

```bash
badi-cal --today
```

```
Today:  2026-02-13
Badí':  8 Mulk, 182 B.E.
        (Dominion)
```

### Show a full Badí' year

```bash
badi-cal 182
```

Renders all 19 months plus Ayyám-i-Há for Badí' year 182.

### Show a specific month

```bash
badi-cal 182 1     # Month 1 (Bahá)
badi-cal 182 19    # Month 19 ('Alá')
badi-cal 182 0     # Ayyám-i-Há (intercalary days)
```

### Convert a Gregorian date

```bash
badi-cal --gregorian 2025-03-20
```

```
2025-03-20 = 1 Bahá 182 B.E.
  Bahá means "Splendour"
```

### Disable color output

```bash
badi-cal --no-color
```

---

## Events

Store local events tied to Gregorian dates. Events display inline in the calendar grid.

### Add an event

```bash
badi-cal --add-event "Naw-Rúz Festival" --date 2025-03-20
```

### View events

Events appear automatically when viewing a month that contains them:

```
     Bahá (Splendour) · Month 1 · 182 B.E.

    Su     Mo     Tu     We     Th     Fr     Sa
                                 1      2      3
                                20     21     22
  1: Naw-Rúz Festival
     4      5      6      7      8      9     10
    ...
```

### Event storage

Events are stored in a JSON file at:

```
~/.badi_calendar/events.json
```

Format:

```json
{
  "2025-03-20": [
    { "title": "Naw-Rúz Festival" }
  ],
  "2025-05-23": [
    { "title": "Declaration of the Báb" }
  ]
}
```

You can edit this file directly to add, modify, or remove events.

---

## Calendar display

Each month is rendered as a two-line grid:

| Line | Content |
|------|---------|
| **Top** | Badí' day number (1–19), full brightness |
| **Bottom** | Gregorian day number, dimmed. Month name shown on the 1st only (e.g. `1 Apr`) |

Today's date is highlighted with reverse video when color is enabled.

### The 19 months

| # | Name | Meaning | Approx. Gregorian start |
|---|------|---------|------------------------|
| 1 | Bahá | Splendour | Mar 20 |
| 2 | Jalál | Glory | Apr 8 |
| 3 | Jamál | Beauty | Apr 27 |
| 4 | 'Aẓamat | Grandeur | May 16 |
| 5 | Núr | Light | Jun 4 |
| 6 | Raḥmat | Mercy | Jun 23 |
| 7 | Kalimát | Words | Jul 12 |
| 8 | Kamál | Perfection | Jul 31 |
| 9 | Asmá' | Names | Aug 19 |
| 10 | 'Izzat | Might | Sep 7 |
| 11 | Mashíyyat | Will | Sep 26 |
| 12 | 'Ilm | Knowledge | Oct 15 |
| 13 | Qudrat | Power | Nov 3 |
| 14 | Qawl | Speech | Nov 22 |
| 15 | Masá'il | Questions | Dec 11 |
| 16 | Sharaf | Honour | Dec 30 |
| 17 | Sulṭán | Sovereignty | Jan 18 |
| 18 | Mulk | Dominion | Feb 6 |
| — | Ayyám-i-Há | Intercalary Days | Feb 25 (4–5 days) |
| 19 | 'Alá' | Loftiness | Mar 1 |

---

## Project structure

```
BadiCal/
├── badi_calendar/
│   ├── __init__.py          # Package marker
│   ├── __main__.py          # python -m entry point
│   ├── main.py              # CLI entry point
│   ├── cli.py               # Argument parsing and dispatch
│   ├── conversion.py        # Gregorian ↔ Badí' conversion engine
│   ├── calendar_engine.py   # Month/year day computation
│   ├── renderer.py          # Terminal grid rendering
│   └── events.py            # Local event storage (~/.badi_calendar/)
├── tests/
│   ├── test_conversion.py   # 18 conversion + roundtrip tests
│   └── test_renderer.py     # 6 rendering tests
├── pyproject.toml
├── LICENSE
└── README.md
```

### Design principles

- **Separation of concerns** — conversion, computation, rendering, and I/O are in separate modules
- **Gregorian internally** — all dates stored and computed as Gregorian; Badí' dates derived via conversion
- **Pure functions** — conversion engine is stateless and testable
- **No global state** — all data flows through function arguments
- **Zero dependencies** — runs on the Python standard library alone

---

## Tests

```bash
uv venv
source .venv/bin/activate
uv pip install -e . pytest
pytest -v
```

```
tests/test_conversion.py   18 passed
tests/test_renderer.py      6 passed
──────────────────────────────────
               total       24 passed
```

Tests cover:

- Naw-Rúz date table lookups (pre/post-2015 reform)
- Gregorian → Badí' conversion for all month types
- Badí' → Gregorian conversion
- Full-year roundtrip (every day of year 182)
- Intercalary day calculation (4-day and 5-day years)
- Month boundary transitions
- Renderer output structure and event display

---

## Notes

- **Day boundary**: midnight (not sunset), matching civil convention
- **Timezone**: uses local system date; timezone-unaware
- **Naw-Rúz dates**: determined by vernal equinox before sunset in Tehran (post-2015 reform). Pre-2015 defaults to March 21. The internal table covers 2015–2063 and can be extended in `conversion.py`
- **Terminal**: assumes UTF-8 support and standard ANSI color codes

---

## License

This project is licensed under the [MIT License](LICENSE).
