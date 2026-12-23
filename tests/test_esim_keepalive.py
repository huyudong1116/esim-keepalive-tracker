from datetime import date
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from esim_keepalive import Card, render


def test_deadline_and_days_left():
    card = Card("A", "Carrier", "GB", date(2026, 12, 1), 90)
    assert card.deadline == date(2027, 3, 1)
    assert card.days_left(date(2026, 12, 24)) == 67


def test_status_thresholds():
    card = Card("A", "Carrier", "GB", date(2026, 12, 1), 90)
    assert card.status(date(2026, 12, 24)) == "OK"
    assert card.status(date(2027, 2, 20)) == "DUE SOON"
    assert card.status(date(2027, 3, 2)) == "OVERDUE"


def test_render_sorts_by_urgency():
    soon = Card("Soon", "C1", "GB", date(2026, 10, 1), 90)
    later = Card("Later", "C2", "DE", date(2026, 12, 1), 365)
    out = render([later, soon], date(2026, 12, 24))
    assert out.index("Soon") < out.index("Later")
