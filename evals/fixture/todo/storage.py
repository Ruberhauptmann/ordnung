"""JSON-file storage for tasks."""

import json
from pathlib import Path

DB_PATH = Path("tasks.json")


def load_tasks(path=None):
    path = Path(path) if path else DB_PATH
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks, path=None):
    path = Path(path) if path else DB_PATH
    with open(path, 'w', encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)
        f.write("\n")

