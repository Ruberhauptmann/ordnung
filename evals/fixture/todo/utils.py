"""Small helpers for todo."""

from datetime import datetime


def parse_due(due):
    "Parse a due-date string (YYYY-MM-DD) into a date."
    return datetime.strptime(due, "%Y-%m-%d").date()


def slugify(text):
    "Turn a task title into a filesystem-safe slug."
    return "-".join(text.lower().split())

