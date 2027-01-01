"""Check that a governed AGENTS.md matches its composed source.

The check is the drift gate: a committed AGENTS.md that no longer matches
what `ordnung compose` would produce, or that breaks the context budget,
fails with a concrete problem. Composed files are contracts, and this is
the auditor.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from ordnung.compose import compose, declared_skills, project_from_file
from ordnung.skills import skills_in_sync

CONTEXT_BUDGET = 150
REQUIRED_SECTIONS = ("## This project", "### Invariants", "### Escalation list")


@dataclass
class Report:
    ok: bool = True
    problems: list[str] = field(default_factory=list)


def check(
    root: Path,
    project: str | None,
    repo: Path | None = None,
    output: Path | None = None,
) -> Report:
    """Compare a committed AGENTS.md (or fixture file) against its source.

    ``root`` is the ordnung repository; ``repo`` the governed repository whose
    ``AGENTS.md`` is checked, or ``output`` an explicit file path (used for
    composed files kept outside their repo, like the eval fixture). When
    ``project`` is None, it is inferred from the target file's title line.
    """
    report = Report()
    actual_path = Path(output) if output else Path(repo or ".") / "AGENTS.md"
    if project is None:
        project = project_from_file(actual_path)
        if project is None:
            report.ok = False
            report.problems.append(
                f"{actual_path}: cannot infer the project; run `ordnung compose`"
                " or pass --project"
            )
            return report
    try:
        expected = compose(root, project)
    except Exception as exc:  # a broken source is also a failed check
        report.ok = False
        report.problems.append(f"composition failed: {exc}")
        return report
    if not actual_path.exists():
        report.ok = False
        report.problems.append(
            f"{actual_path}: missing (run: ordnung compose --project {project})"
        )
        return report
    if actual_path.read_text(encoding="utf-8") != expected:
        report.ok = False
        report.problems.append(
            f"{actual_path}: drifted from composed source"
            f" (run: ordnung compose --project {project})"
        )
    line_count = len(expected.splitlines())
    if line_count > CONTEXT_BUDGET:
        report.ok = False
        report.problems.append(
            f"composed AGENTS.md is {line_count} lines, over the {CONTEXT_BUDGET}-line"
            " context budget; trim the source, not the budget"
        )
    for section in REQUIRED_SECTIONS:
        if section not in expected:
            report.ok = False
            report.problems.append(f"composed AGENTS.md missing required section: {section}")
    if output is None:
        repo_path = Path(repo or ".")
        for problem in skills_in_sync(root, repo_path, declared_skills(root, project)):
            report.ok = False
            report.problems.append(problem)
    return report
