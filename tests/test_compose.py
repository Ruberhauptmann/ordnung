"""Tests for ordnung.compose."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from ordnung.compose import ComposeError, compose, load_delta, project_from_file

REPO_ROOT = Path(__file__).resolve().parents[1]


def make_root(tmp_path: Path) -> Path:
    """Build a synthetic ordnung source tree for isolated tests."""
    (tmp_path / "core").mkdir()
    (tmp_path / "templates").mkdir()
    (tmp_path / "projects").mkdir()
    (tmp_path / "core" / "AGENTS.core.md").write_text(
        "# AGENTS.core: rules\n\n## How you work\n\n- Read before you write.\n",
        encoding="utf-8",
    )
    (tmp_path / "core" / "slop-rules.md").write_text(
        "# Slop rules\n\n## Budgets\n\n| Thing | Budget |\n|---|---|\n| File | <= 400 |\n",
        encoding="utf-8",
    )
    (tmp_path / "templates" / "python.md").write_text(
        "# Template: Python\n\n## Language section: Python\n\n- Type hints everywhere.\n",
        encoding="utf-8",
    )
    (tmp_path / "projects" / "alpha.md").write_text(
        "---\nproject: alpha\nlanguage: python\n---\n\n## This project\n\n"
        "alpha is synthetic.\n\n### Invariants\n\n- None yet.\n\n### Escalation list\n\n- Ask first.\n",
        encoding="utf-8",
    )
    return tmp_path


def test_compose_contains_all_parts_in_order(tmp_path: Path) -> None:
    text = compose(make_root(tmp_path), "alpha")
    header = text.index("# AGENTS.md: alpha")
    core = text.index("## How you work")
    slop = text.index("## Budgets")
    language = text.index("## Language: Python")
    project = text.index("## This project")
    assert header < core < slop < language < project


def test_compose_strips_source_titles_and_meta(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    (root / "core" / "AGENTS.core.md").write_text(
        "> Meta commentary for the source repo.\n\n# AGENTS.core: rules\n\n## How you work\n\n- Rules.\n",
        encoding="utf-8",
    )
    text = compose(root, "alpha")
    assert "Meta commentary" not in text
    assert "AGENTS.core: rules" not in text
    assert "## How you work" in text


def test_compose_keeps_heading_hierarchy_flat(tmp_path: Path) -> None:
    text = compose(make_root(tmp_path), "alpha")
    headings = [line for line in text.splitlines() if re.match(r"^#{1,6} ", line)]
    assert headings[0] == "# AGENTS.md: alpha"
    assert not any(h.startswith("####") for h in headings), "composed sections collapsed too deep"


def test_compose_is_deterministic(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    assert compose(root, "alpha") == compose(root, "alpha")


def test_load_delta_rejects_missing_frontmatter(tmp_path: Path) -> None:
    bad = tmp_path / "beta.md"
    bad.write_text("## This project\n\nno frontmatter\n", encoding="utf-8")
    with pytest.raises(ComposeError, match="frontmatter"):
        load_delta(bad)


def test_compose_rejects_unknown_language(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    (root / "projects" / "cobol.md").write_text(
        "---\nproject: cobol\nlanguage: cobol\n---\n\n## This project\n\nold.\n",
        encoding="utf-8",
    )
    with pytest.raises(ComposeError, match="no template for language 'cobol'"):
        compose(root, "cobol")


def test_delta_language_override_replaces_template(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    (root / "projects" / "gamma.md").write_text(
        "---\nproject: gamma\nlanguage: python\n---\n\n"
        "## Language: Python\n\n- Overridden: this project has no uv.\n\n"
        "## This project\n\ngamma is special.\n",
        encoding="utf-8",
    )
    text = compose(root, "gamma")
    assert "## Language: Python" in text
    assert "Type hints everywhere" not in text, "template language section leaked in"
    assert "## This project" in text


def test_load_delta_parses_declared_skills(tmp_path: Path) -> None:
    delta = tmp_path / "skilled.md"
    delta.write_text(
        "---\nproject: skilled\nlanguage: python\nskills: one, two , three\n---\n\n"
        "## This project\n\nskilled.\n",
        encoding="utf-8",
    )
    assert load_delta(delta).skills == ("one", "two", "three")


def test_project_from_file_infers_name(tmp_path: Path) -> None:
    composed = tmp_path / "AGENTS.md"
    composed.write_text("# AGENTS.md: alpha\n\nbody\n", encoding="utf-8")
    assert project_from_file(composed) == "alpha"


def test_project_from_file_returns_none(tmp_path: Path) -> None:
    untitled = tmp_path / "AGENTS.md"
    untitled.write_text("# Some other title\n", encoding="utf-8")
    assert project_from_file(untitled) is None
    assert project_from_file(tmp_path / "missing.md") is None


def test_real_repo_fixture_composes() -> None:
    text = compose(REPO_ROOT, "fixture")
    assert text.startswith("# AGENTS.md: fixture")
    assert "## This project" in text
    assert "## Language: Python" in text
