"""Local event storage in ~/.badi_calendar/events.json."""

import json
from datetime import date
from pathlib import Path

EVENTS_DIR = Path.home() / ".badi_calendar"
EVENTS_FILE = EVENTS_DIR / "events.json"


def load_events() -> dict[str, list[dict]]:
    """Load all events from disk. Returns {ISO-date: [event, ...]}."""
    if not EVENTS_FILE.exists():
        return {}
    try:
        with open(EVENTS_FILE) as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def save_events(events: dict[str, list[dict]]) -> None:
    """Persist events dict to disk."""
    EVENTS_DIR.mkdir(parents=True, exist_ok=True)
    with open(EVENTS_FILE, "w") as f:
        json.dump(events, f, indent=2)


def get_events_for_date(greg_date: date, events: dict | None = None) -> list[dict]:
    """Get events for a specific Gregorian date."""
    if events is None:
        events = load_events()
    return events.get(greg_date.isoformat(), [])


def add_event(greg_date: date, title: str) -> None:
    """Add an event on a Gregorian date."""
    events = load_events()
    key = greg_date.isoformat()
    if key not in events:
        events[key] = []
    events[key].append({"title": title})
    save_events(events)


def remove_event(greg_date: date, index: int) -> bool:
    """Remove an event by index. Returns True if removed."""
    events = load_events()
    key = greg_date.isoformat()
    if key not in events or index >= len(events[key]):
        return False
    events[key].pop(index)
    if not events[key]:
        del events[key]
    save_events(events)
    return True
