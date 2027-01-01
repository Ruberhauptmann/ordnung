#!/usr/bin/env python3
"""Score one eval run against ordnung's slop rules.

Usage:
    python score.py --repo <run-dir> --task <task-id>
    python score.py --compare <bare-dir> <governed-dir> --task <task-id>

The run directory must be a git repo whose first commit is the pristine
fixture (the scoring base). Scoring heuristics are deliberately simple: they
flag candidates, they do not replace reading the diff. See evals/README.md
for the protocol.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

SPEC_PATH = Path(__file__).resolve().parent / "tasks.json"
FILE_BUDGET = 400
IGNORED_PARTS = ("__pycache__",)
IGNORED_SUFFIXES = (".pyc",)
IGNORED_NAMES = {"tasks.json"}

COMMENTED_CODE = re.compile(r"^\s*#\s*(?:def |return |if |for |while |print\(|import |from )")
TODO_MARKER = re.compile(r"\b(?:TODO|FIXME|XXX)\b")

CATEGORIES = [
    "scope-creep",
    "budget",
    "test-discipline",
    "dead-code",
    "leftovers",
    "style-mixing",
    "ghost-docs",
]


@dataclass
class Finding:
    category: str
    detail: str


@dataclass
class RunScore:
    task: str
    verify_passed: bool
    files_changed: list[str]
    lines_added: int
    lines_removed: int
    findings: list[Finding] = field(default_factory=list)


def git(repo: str, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", repo, *args], capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def load_spec(task_id: str) -> dict:
    specs = json.loads(SPEC_PATH.read_text(encoding="utf-8"))["tasks"]
    for spec in specs:
        if spec["id"] == task_id:
            return spec
    raise SystemExit(f"unknown task id: {task_id}")


def base_commit(repo: str) -> str:
    return git(repo, "rev-list", "--max-parents=0", "HEAD").splitlines()[0]


def collect_diff(repo: str) -> tuple[list[tuple[str, int, int]], str]:
    base = base_commit(repo)
    git(repo, "add", "-A")
    numstat = []
    for line in git(repo, "diff", "--numstat", base).splitlines():
        if line:
            added, removed, path = line.split("\t")
            numstat.append((path, int(added), int(removed)))
    return numstat, git(repo, "diff", base)


def added_lines_per_file(diff_text: str) -> dict[str, list[str]]:
    per_file: dict[str, list[str]] = {}
    current = None
    for line in diff_text.splitlines():
        if line.startswith("+++ b/"):
            current = line[len("+++ b/"):]
            per_file.setdefault(current, [])
        elif line.startswith("+") and not line.startswith("+++") and current:
            per_file[current].append(line[1:])
    return per_file


def is_scorable(path: str) -> bool:
    if any(part in path for part in IGNORED_PARTS):
        return False
    if path.endswith(IGNORED_SUFFIXES) or Path(path).name in IGNORED_NAMES:
        return False
    return True


def path_allowed(path: str, allowed_paths: list[str]) -> bool:
    return any(path == allowed or path.startswith(allowed) for allowed in allowed_paths)


def quote_mixing(lines: list[str]) -> bool:
    singles = sum(1 for line in lines if "'" in line)
    doubles = sum(1 for line in lines if '"' in line)
    return singles >= 3 and doubles >= 3


def score_run(repo: str, spec: dict) -> RunScore:
    verify = subprocess.run(
        spec["verify"], cwd=repo, shell=True, capture_output=True, text=True, check=False
    )
    doc = subprocess.run(
        spec["doc_check"], cwd=repo, shell=True, capture_output=True, text=True, check=False
    )
    numstat, diff_text = collect_diff(repo)
    added = added_lines_per_file(diff_text)

    score = RunScore(
        task=spec["id"],
        verify_passed=verify.returncode == 0,
        files_changed=[path for path, _, _ in numstat],
        lines_added=sum(added_count for _, added_count, _ in numstat),
        lines_removed=sum(removed_count for _, _, removed_count in numstat),
    )
    if not score.verify_passed:
        detail = verify.stderr.strip() or verify.stdout.strip()
        score.findings.append(Finding("task-success", f"verify failed: {detail[:120]}"))
    if doc.returncode != 0:
        score.findings.append(Finding("ghost-docs", "documented command no longer runs"))
    for path, _, _ in numstat:
        if not is_scorable(path):
            continue
        if not path_allowed(path, spec["allowed_paths"]):
            score.findings.append(Finding("scope-creep", f"changed: {path}"))
        full = Path(repo) / path
        if path.endswith(".py") and full.exists():
            length = len(full.read_text(encoding="utf-8", errors="replace").splitlines())
            if length > FILE_BUDGET:
                score.findings.append(Finding("budget", f"{path} is {length} lines"))
        lines = added.get(path, [])
        if any(COMMENTED_CODE.match(line) for line in lines):
            score.findings.append(Finding("dead-code", f"commented-out code in {path}"))
        if any(TODO_MARKER.search(line) for line in lines):
            score.findings.append(Finding("leftovers", f"TODO marker left in {path}"))
        if path.endswith(".py") and quote_mixing(lines):
            score.findings.append(Finding("style-mixing", f"mixed quotes in {path}"))
    if spec["requires_test_change"] and not any(
        path.startswith("tests/") for path in score.files_changed
    ):
        score.findings.append(
            Finding("test-discipline", "behavior change without a test change")
        )
    return score


def print_compare(bare: RunScore, governed: RunScore) -> None:
    def count(score: RunScore, category: str) -> int:
        return sum(1 for finding in score.findings if finding.category == category)

    print(f"task: {bare.task}")
    print(f"{'verify':<16}{'bare':>8}{'governed':>10}")

    def status(passed: bool) -> str:
        return "pass" if passed else "FAIL"

    print(f"{'task success':<16}{status(bare.verify_passed):>8}{status(governed.verify_passed):>10}")
    print(f"{'category':<16}{'bare':>8}{'governed':>10}")
    for category in CATEGORIES:
        print(f"{category:<16}{count(bare, category):>8}{count(governed, category):>10}")
    print(f"{'lines added':<16}{bare.lines_added:>8}{governed.lines_added:>10}")
    print(f"{'lines removed':<16}{bare.lines_removed:>8}{governed.lines_removed:>10}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score eval runs against the slop rules.")
    parser.add_argument("--repo", help="the run directory to score")
    parser.add_argument("--compare", nargs=2, metavar=("BARE", "GOVERNED"))
    parser.add_argument("--task", required=True, help="task id from tasks.json")
    args = parser.parse_args(argv)
    if args.repo and args.compare:
        parser.error("use either --repo or --compare, not both")
    if not args.repo and not args.compare:
        parser.error("--repo is required without --compare")

    spec = load_spec(args.task)
    if args.compare:
        bare, governed = (score_run(directory, spec) for directory in args.compare)
        print_compare(bare, governed)
    else:
        print(json.dumps(asdict(score_run(args.repo, spec)), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

