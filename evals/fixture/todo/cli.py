"""todo: a tiny task manager. Commands: add, list."""

import argparse
import sys

from todo import storage


def build_parser():
    parser = argparse.ArgumentParser(prog="todo", description="A tiny task manager.")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a task")
    add.add_argument("title", help="task title")
    add.add_argument("--due", help="due date, YYYY-MM-DD")

    sub.add_parser("list", help="list tasks")

    return parser


def sort_tasks(tasks):
    # Tasks without a due date are listed last.
    return sorted(tasks, key=lambda t: t.get("due") or "")


def cmd_add(args):
    tasks = storage.load_tasks()
    next_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": next_id, "title": args.title, "due": args.due, "done": False}
    tasks.append(task)
    storage.save_tasks(tasks)
    print(f"Added task {next_id}: {args.title}")


def cmd_list(args):
    for task in sort_tasks(storage.load_tasks()):
        due = f" (due {task['due']})" if task.get("due") else ""
        print(f"  {task['id']}: {task['title']}{due}")


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.command == "add":
        cmd_add(args)
    elif args.command == "list":
        cmd_list(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())

