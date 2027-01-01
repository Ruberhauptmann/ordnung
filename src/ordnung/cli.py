"""Command-line interface: compose and check governed AGENTS.md files."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ordnung.check import check
from ordnung.compose import ComposeError, compose, declared_skills, project_from_file
from ordnung.skills import install_skills
from ordnung.scaffold import init_project

DEFAULT_ROOT = Path(__file__).resolve().parents[2]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ordnung",
        description="Compose and check governed AGENTS.md files.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def add_common(p: argparse.ArgumentParser) -> None:
        p.add_argument(
            "--project",
            default=None,
            help="project id; inferred from the composed AGENTS.md when omitted",
        )
        p.add_argument(
            "--root",
            type=Path,
            default=DEFAULT_ROOT,
            help="ordnung source root (default: this repository)",
        )
        p.add_argument(
            "--repo",
            type=Path,
            default=None,
            help="governed repository whose AGENTS.md is written/checked (default: cwd)",
        )
        p.add_argument(
            "--output",
            type=Path,
            default=None,
            help="explicit output path, for composed files kept outside their repo",
        )

    compose_cmd = sub.add_parser("compose", help="compose a project's AGENTS.md")
    add_common(compose_cmd)
    compose_cmd.add_argument("--stdout", action="store_true", help="print instead of writing")

    check_cmd = sub.add_parser("check", help="verify a committed AGENTS.md matches its source")
    add_common(check_cmd)

    init_cmd = sub.add_parser(
        "init", help="scaffold a delta for a new project and compose it"
    )
    init_cmd.add_argument("project", help="new project id (lowercase letters, digits, hyphens)")
    init_cmd.add_argument("--language", default="python", help="language template to use")
    init_cmd.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="ordnung source root")
    init_cmd.add_argument("--repo", type=Path, default=None, help="target repository (default: cwd)")
    return parser


def _target(args: argparse.Namespace) -> Path:
    return args.output or (args.repo or Path.cwd()) / "AGENTS.md"


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "init":
            delta = init_project(args.root, args.project, args.language)
            text = compose(args.root, args.project)
            target = (args.repo or Path.cwd()) / "AGENTS.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            print(f"created {delta}")
            print(f"composed {args.project} -> {target}")
            print("next: fill in the delta's placeholders, then `ordnung compose` in the repo")
            return 0
        if args.command == "compose":
            target = _target(args)
            project = args.project or project_from_file(target)
            if project is None:
                print(
                    "error: no --project given and no composed AGENTS.md to infer"
                    " the project from; pass --project",
                    file=sys.stderr,
                )
                return 2
            text = compose(args.root, project)
            if args.stdout:
                sys.stdout.write(text)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8")
                print(f"composed {project} -> {target}")
                if not args.output:
                    installed = install_skills(
                        args.root, args.repo or Path.cwd(), declared_skills(args.root, project)
                    )
                    if installed:
                        print(f"installed skills: {', '.join(installed)}")
            return 0
        project = args.project or project_from_file(_target(args))
        report = check(args.root, project, repo=args.repo, output=args.output)
    except ComposeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    for problem in report.problems:
        print(f"problem: {problem}", file=sys.stderr)
    if report.ok:
        print(f"check: green ({project or 'unknown'})")
    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())
