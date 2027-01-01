"""Scaffold a delta for a brand-new governed project.

`ordnung init` is the greenfield entry point: it writes a minimal, honest
delta (placeholders instead of invented invariants), so a new project is
governed from commit zero and grows its governance by recomposing.
"""

from __future__ import annotations

import re
from pathlib import Path

from ordnung.compose import ComposeError, LANGUAGE_TEMPLATES

PROJECT_NAME = re.compile(r"[a-z0-9][a-z0-9-]*")

DELTA_TEMPLATE = """---
project: {project}
language: {language}
---

## This project

<One line on what this will be.>

### Repository map

- <Fill in as the first modules appear; recompose after.>

### Invariants

- <What must never silently change once it exists.>

### Testing philosophy

- pytest in `tests/`; behavior changes start with a failing test.

### Git conventions

- `main` only; imperative commit subjects.

### Escalation list

Ask before: new dependencies, deleting working code.
"""


def init_project(root: Path, project: str, language: str) -> Path:
    """Create the delta skeleton for a new project; refuse to overwrite.

    Returns the delta path. Raises ComposeError on an invalid name, an
    unknown language, or an existing delta.
    """
    root = Path(root)
    if not PROJECT_NAME.fullmatch(project):
        raise ComposeError(
            f"invalid project name {project!r}: use lowercase letters, digits, hyphens"
        )
    if not (root / "templates" / f"{language}.md").exists():
        available = sorted(
            p.stem for p in (root / "templates").glob("*.md") if p.stem not in LANGUAGE_TEMPLATES
        )
        raise ComposeError(
            f"no template for language {language!r} (available: {', '.join(available)})"
        )
    delta_path = root / "projects" / f"{project}.md"
    if delta_path.exists():
        raise ComposeError(f"{delta_path}: delta already exists; edit it, do not re-init")
    delta_path.write_text(DELTA_TEMPLATE.format(project=project, language=language),
                          encoding="utf-8")
    return delta_path
