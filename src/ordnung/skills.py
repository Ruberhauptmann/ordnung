"""Install the delta's declared skills into a governed repository.

A delta declares its project-scope skills in frontmatter
(`skills: name-one, name-two`). Compose installs them into
``<repo>/.agents/skills/`` (pinned copies, shared with collaborators and
cloud tasks); check verifies they stay in sync with the ordnung source.
"""

from __future__ import annotations

import shutil
from pathlib import Path

from ordnung.compose import ComposeError


def install_skills(root: Path, repo: Path, skills: tuple[str, ...]) -> list[str]:
    """Copy the declared skills into <repo>/.agents/skills/.

    Replaces same-named skills wholesale; other skills in the target are
    left untouched. Returns the installed names in declaration order.
    """
    if not skills:
        return []
    for name in skills:
        if not (Path(root) / "skills" / name / "SKILL.md").exists():
            raise ComposeError(f"unknown skill: {name!r} (no skills/{name}/SKILL.md)")
    target_root = Path(repo) / ".agents" / "skills"
    for name in skills:
        target = target_root / name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(Path(root) / "skills" / name, target)
    return list(skills)


def skills_in_sync(root: Path, repo: Path, skills: tuple[str, ...]) -> list[str]:
    """Return problems for declared skills missing or drifted in the repo."""
    problems: list[str] = []
    for name in skills:
        source = Path(root) / "skills" / name
        target = Path(repo) / ".agents" / "skills" / name
        if not (source / "SKILL.md").exists():
            problems.append(f"unknown skill declared in delta: {name!r}")
            continue
        if not (target / "SKILL.md").exists():
            problems.append(f"{target}: missing (run: ordnung compose)")
            continue
        for file in sorted(p for p in source.rglob("*") if p.is_file()):
            target_file = target / file.relative_to(source)
            if not target_file.exists() or target_file.read_bytes() != file.read_bytes():
                problems.append(f"{target_file}: drifted from ordnung source")
                break
    return problems
