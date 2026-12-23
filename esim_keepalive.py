#!/usr/bin/env python3
"""Track prepaid SIM/eSIM keep-alive deadlines from a local JSON file.

No network access, no carrier login, no personal data leaves the machine.
Each card records the last chargeable activity date and the carrier's
inactivity window in days. The tool reports days remaining and flags
cards that need attention before the number is disconnected.
"""
import argparse
import json
import sys
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path


@dataclass
class Card:
    name: str
    carrier: str
    country: str
    last_activity: date
    window_days: int
    balance: str = ""
    note: str = ""

    @property
    def deadline(self) -> date:
        return self.last_activity + timedelta(days=self.window_days)

    def days_left(self, today: date) -> int:
        return (self.deadline - today).days

    def status(self, today: date, warn_days: int = 14) -> str:
        left = self.days_left(today)
        if left < 0:
            return "OVERDUE"
        if left <= warn_days:
            return "DUE SOON"
        return "OK"


def load_cards(path: Path) -> list[Card]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    cards = []
    for item in raw:
        cards.append(Card(
            name=item["name"],
            carrier=item.get("carrier", ""),
            country=item.get("country", ""),
            last_activity=date.fromisoformat(item["last_activity"]),
            window_days=int(item["window_days"]),
            balance=item.get("balance", ""),
            note=item.get("note", ""),
        ))
    return cards


def render(cards: list[Card], today: date, warn_days: int = 14) -> str:
    rows = sorted(cards, key=lambda c: c.days_left(today))
    lines = [f"{'Card':<22} {'Carrier':<16} {'Deadline':<12} {'Left':>6}  Status"]
    lines.append("-" * 72)
    for card in rows:
        lines.append(
            f"{card.name:<22} {card.carrier:<16} {card.deadline.isoformat():<12} "
            f"{card.days_left(today):>6}  {card.status(today, warn_days)}"
        )
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file with card records")
    parser.add_argument("--warn-days", type=int, default=14)
    parser.add_argument("--today", help="override today, YYYY-MM-DD, for testing")
    args = parser.parse_args(argv)
    today = date.fromisoformat(args.today) if args.today else date.today()
    cards = load_cards(Path(args.file))
    print(render(cards, today, args.warn_days))
    return 1 if any(c.status(today, args.warn_days) != "OK" for c in cards) else 0


if __name__ == "__main__":
    sys.exit(main())
