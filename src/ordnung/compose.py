"""Compose a governed project's AGENTS.md from ordnung's parts.

A project's AGENTS.md is never hand-written. It composes from, in order:

1. ``core/AGENTS.core.md``      universal working rules
2. ``core/slop-rules.md``       budgets and red flags
3. ``templates/<language>.md``  the language section
4. ``projects/<project>.md``    the delta: the project's own section

The composition is deterministic, so drift between a committed AGENTS.md and
its source is always detectable (see ``ordnung.check``).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

COMPOSED_NOTE = (
    "> Composed by `ordnung compose` from the ordnung sources. Do not hand-edit;"
    " change core, templates, or the project delta instead."
)

LANGUAGE_TEMPLATES = {"adr", "project", "design"}


class ComposeError(Exception):
    """Raised when the parts of a composition are missing or malformed."""


@dataclass(frozen=True)
class Delta:
    project: str
    language: str
    section: str
    skills: tuple[str, ...] = ()


def load_delta(delta_path: Path) -> Delta:
    """Load and validate a project delta file."""
    if not delta_path.exists():
        raise ComposeError(f"no project delta at {delta_path}")
    lines = delta_path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ComposeError(f"{delta_path}: missing frontmatter")
    try:
        end = lines[1:].index("---") + 1
    except ValueError as exc:
        raise ComposeError(f"{delta_path}: unterminated frontmatter") from exc
    meta: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" not in line:
            raise ComposeError(f"{delta_path}: bad frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()
    for required in ("project", "language"):
        if required not in meta:
            raise ComposeError(f"{delta_path}: missing required key {required!r}")
    section = "\n".join(lines[end + 1 :]).strip("\n")
    if not section:
        raise ComposeError(f"{delta_path}: empty project section")
    skills = tuple(name.strip() for name in meta.get("skills", "").split(",") if name.strip())
    return Delta(
        project=meta["project"], language=meta["language"], section=section, skills=skills
    )


def project_from_file(path: Path) -> str | None:
    """Infer the project name from a composed file's title line."""
    if not path.exists():
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines:
        match = re.match(r"^# AGENTS\.md: (.+)$", lines[0])
        if match:
            return match.group(1).strip()
    return None


def declared_skills(root: Path, project: str) -> tuple[str, ...]:
    """The project-scope skills declared in the delta's frontmatter."""
    return load_delta(Path(root) / "projects" / f"{project}.md").skills


def _body(markdown: str) -> str:
    """Drop leading meta: blockquote lines, blanks, and the source title.

    The source H1 (and the blockquote above it) documents the ordnung repo,
    not the agent reading a composed file; section content starts at the
    first H2. Returns the remainder verbatim.
    """
    lines = markdown.splitlines()
    index = 0
    while index < len(lines):
        stripped = lines[index].strip()
        if not stripped or stripped.startswith(">") or re.match(r"^# ", stripped):
            index += 1
            continue
        break
    return "\n".join(lines[index:]).strip("\n")


def compose(root: Path, project: str) -> str:
    """Compose the AGENTS.md text for a governed project.

    ``root`` is the ordnung repository (core/, templates/, projects/).
    Raises ComposeError on missing or malformed parts.
    """
    root = Path(root)
    delta = load_delta(root / "projects" / f"{project}.md")
    if delta.project != project:
        raise ComposeError(f"delta project {delta.project!r} does not match name {project!r}")
    language_path = root / "templates" / f"{delta.language}.md"
    if not language_path.exists():
        available = sorted(
            p.stem for p in (root / "templates").glob("*.md") if p.stem not in LANGUAGE_TEMPLATES
        )
        raise ComposeError(
            f"no template for language {delta.language!r} (available: {', '.join(available)})"
        )
    core = _body((root / "core" / "AGENTS.core.md").read_text(encoding="utf-8"))
    slop = _body((root / "core" / "slop-rules.md").read_text(encoding="utf-8"))
    if re.match(r"^## Language:", delta.section):
        # The delta overrides the language section wholesale; it owns
        # everything after slop. Deltas do this when the template's default
        # commands would not hold for the project (doc truth over defaults).
        tail = delta.section
        language = ""
    else:
        language = _body(language_path.read_text(encoding="utf-8")).replace(
            "## Language section:", "## Language:", 1
        )
        tail = delta.section
    parts = [
        f"# AGENTS.md: {project}",
        "",
        COMPOSED_NOTE,
        "",
        core,
        "",
        slop,
        "",
    ]
    for section in (language, tail):
        if section:
            parts.extend([section, ""])
    return "\n".join(parts)
