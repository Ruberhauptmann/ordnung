"""Tests for ordnung.skills."""

from __future__ import annotations

from pathlib import Path

import pytest

from ordnung.compose import ComposeError
from ordnung.skills import install_skills, skills_in_sync


def make_root_with_skills(tmp_path: Path) -> Path:
    (tmp_path / "skills").mkdir()
    for name in ("alpha-skill", "beta-skill"):
        skill = tmp_path / "skills" / name
        skill.mkdir()
        (skill / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: test skill.\n---\n\n# {name}\n",
            encoding="utf-8",
        )
    return tmp_path


def test_install_skills_copies_declared(tmp_path: Path) -> None:
    root = make_root_with_skills(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    installed = install_skills(root, repo, ("alpha-skill", "beta-skill"))
    assert installed == ["alpha-skill", "beta-skill"]
    assert (repo / ".agents" / "skills" / "alpha-skill" / "SKILL.md").exists()


def test_install_skills_replaces_existing(tmp_path: Path) -> None:
    root = make_root_with_skills(tmp_path)
    repo = tmp_path / "repo"
    target = repo / ".agents" / "skills" / "alpha-skill"
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text("stale content\n", encoding="utf-8")
    install_skills(root, repo, ("alpha-skill",))
    assert "stale" not in (target / "SKILL.md").read_text(encoding="utf-8")


def test_install_skills_unknown_raises(tmp_path: Path) -> None:
    root = make_root_with_skills(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    with pytest.raises(ComposeError, match="unknown skill"):
        install_skills(root, repo, ("nope",))


def test_skills_in_sync_flags_drift_and_missing(tmp_path: Path) -> None:
    root = make_root_with_skills(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    install_skills(root, repo, ("alpha-skill",))
    assert skills_in_sync(root, repo, ("alpha-skill",)) == []
    target = repo / ".agents" / "skills" / "alpha-skill" / "SKILL.md"
    target.write_text("drifted\n", encoding="utf-8")
    assert any("drifted" in p for p in skills_in_sync(root, repo, ("alpha-skill",)))
    assert any("missing" in p for p in skills_in_sync(root, repo, ("beta-skill",)))


def test_skills_in_sync_flags_unknown_declaration(tmp_path: Path) -> None:
    root = make_root_with_skills(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    assert any("unknown" in p for p in skills_in_sync(root, repo, ("nope",)))
