# eSIM Keep-Alive Tracker

A small, offline command line tool for people who keep prepaid SIM and eSIM
numbers alive across several countries. Many carriers disconnect a number
after a fixed inactivity window unless there is a chargeable activity such
as a sent SMS, a call, data use, or a top-up. The windows differ by carrier,
so the deadlines are easy to lose track of.

This tool keeps the deadlines in one local JSON file and tells you which
card needs attention first. It makes no network requests, never logs in to a
carrier, and your numbers never leave your machine.

## Usage

Copy the example file and edit it with your own cards:

cp cards.example.json cards.json
python3 esim_keepalive.py cards.json

Cards due within 14 days are flagged DUE SOON, cards past the deadline are
flagged OVERDUE, and the exit code is non-zero when any card needs
attention, so it can run from cron or a scheduled reminder.

python3 esim_keepalive.py cards.json --warn-days 30

## Card record format

- name: Your label for the card
- carrier: Carrier name
- country: Country code
- last_activity: Date of the last chargeable activity, YYYY-MM-DD
- window_days: Carrier inactivity window in days
- balance: Optional balance note
- note: Optional reminder, for example what counts as activity

Always confirm the inactivity rule on the carrier's official site. Rules
change, and some carriers count only top-ups or plan purchases while others
also count a sent SMS.

## Tests

python3 -m pytest tests/

## License

MIT
