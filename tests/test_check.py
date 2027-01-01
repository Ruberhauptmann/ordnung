"""Tests for ordnung.check."""

from __future__ import annotations

from pathlib import Path

from ordnung.check import CONTEXT_BUDGET, Report, check
from ordnung.compose import compose

from test_compose import make_root


def write_governed_repo(tmp_path: Path, root: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "AGENTS.md").write_text(compose(root, "alpha"), encoding="utf-8")
    return repo


def test_check_green_on_fresh_composition(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    repo = write_governed_repo(tmp_path, root)
    report = check(root, "alpha", repo=repo)
    assert report == Report(ok=True, problems=[])


def test_check_detects_drift(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    repo = write_governed_repo(tmp_path, root)
    target = repo / "AGENTS.md"
    target.write_text(target.read_text(encoding="utf-8") + "\nsneaky hand edit\n", encoding="utf-8")
    report = check(root, "alpha", repo=repo)
    assert not report.ok
    assert any("drifted" in problem for problem in report.problems)


def test_check_detects_missing_file(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    report = check(root, "alpha", repo=repo)
    assert not report.ok
    assert any("missing" in problem for problem in report.problems)


def test_check_enforces_context_budget(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    filler = "\n".join(f"- Filler rule {i} that nobody needs." for i in range(CONTEXT_BUDGET))
    (root / "core" / "AGENTS.core.md").write_text(
        f"# AGENTS.core: rules\n\n## How you work\n\n{filler}\n", encoding="utf-8"
    )
    repo = write_governed_repo(tmp_path, root)
    report = check(root, "alpha", repo=repo)
    assert not report.ok
    assert any("context budget" in problem for problem in report.problems)


def test_check_supports_explicit_output(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    out = tmp_path / "somewhere" / "fixture-agents.md"
    out.parent.mkdir()
    out.write_text(compose(root, "alpha"), encoding="utf-8")
    assert check(root, "alpha", output=out).ok


def test_check_infers_project_from_title(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    repo = write_governed_repo(tmp_path, root)
    assert check(root, None, repo=repo).ok


def test_check_cannot_infer_without_title(tmp_path: Path) -> None:
    root = make_root(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "AGENTS.md").write_text("# unrelated file\n", encoding="utf-8")
    report = check(root, None, repo=repo)
    assert not report.ok
    assert any("infer" in problem for problem in report.problems)
