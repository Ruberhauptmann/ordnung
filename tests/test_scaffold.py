"""Tests for ordnung.scaffold."""

from __future__ import annotations

from pathlib import Path

import pytest

from ordnung.compose import ComposeError, compose
from ordnung.scaffold import init_project

from test_compose import make_root


def test_init_creates_composable_delta(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    delta = init_project(root, "greenfield", "python")
    assert delta == root / "projects" / "greenfield.md"
    text = compose(root, "greenfield")
    assert text.startswith("# AGENTS.md: greenfield")
    assert "## This project" in text
    assert "## Language: Python" in text


def test_init_refuses_existing_delta(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    init_project(root, "greenfield", "python")
    with pytest.raises(ComposeError, match="already exists"):
        init_project(root, "greenfield", "python")


def test_init_rejects_unknown_language(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    with pytest.raises(ComposeError, match="no template for language 'cobol'"):
        init_project(root, "legacy", "cobol")


def test_init_rejects_invalid_project_name(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    with pytest.raises(ComposeError, match="invalid project name"):
        init_project(root, "Bad_Name", "python")
    with pytest.raises(ComposeError, match="invalid project name"):
        init_project(root, "", "python")
