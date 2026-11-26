"""Local file commands for the short-form growth skill."""

import argparse
import json
import os
from pathlib import Path
import shutil
import sys

from metrics import import_metrics, score
from project import (
    TEMPLATES, add_batch, atomic_write, complete, get_task, lock, read_state,
    seed, validate_task,
)
from tracking import TaskChecks


def init(root: Path, mode: str) -> None:
    if root.exists():
        raise ValueError(f"Target already exists. Use a new project folder: {root}")
    shutil.copytree(TEMPLATES / "project-template", root)
    state = seed(root, mode)
    save(root, state)


def save(root: Path, state: dict) -> None:
    atomic_write(root / "state.json", json.dumps(state, indent=2) + "\n")


def check_setup(root: Path) -> None:
    print(f"Project folder: {'present' if root.is_dir() else 'not initialized'} ({root})")
    if root.is_dir():
        print(f"Project access: read={os.access(root, os.R_OK)} write={os.access(root, os.W_OK)}")
    for name in ("channel.md", "state.json", "learnings/patterns.md"):
        print(f"{name}: {'present' if (root / name).is_file() else 'missing'}")
    supported = sys.version_info >= (3, 11)
    print(f"Python: {sys.version.split()[0]} ({'available' if supported else 'requires 3.11+'})")
    for executable in ("ffmpeg", "ffprobe"):
        print(f"{executable}: {shutil.which(executable) or 'missing from PATH'}")
    print("Playback, rendering, and connected platforms need a task-specific check.")


def show_status(root: Path, state: dict) -> None:
    print(f"Mode: {state['mode']}")
    checks = TaskChecks(root, state)
    for item in state["tasks"]:
        issue = checks.stale(item) if item["status"] == "done" else item["note"]
        if item["status"] == "open" and not issue:
            issue = checks.blocker(item)
        status = "stale" if item["status"] == "done" and issue else item["status"]
        suffix = f" | {issue}" if issue else ""
        print(f"{status:7} {item['id']}{suffix}")


def show_next(root: Path, state: dict) -> None:
    checks = TaskChecks(root, state)
    eligible = (item for item in state["tasks"] if item["status"] == "open"
                or (item["status"] == "done" and checks.stale(item)
                    and not checks.historical(item)))
    item = next((item for item in eligible if not checks.blocker(item)), None)
    if item:
        reason = (checks.stale(item) if item["status"] == "done"
                  else "Prerequisites are current and the task is next in workflow order.")
        print(f"{item['id']} | outputs: {', '.join(item['outputs'])}")
        print(f"Why: {reason}")
        waiting = [f"{task['id']}: {task['note']}" for task in state["tasks"]
                   if task["status"] == "waiting"]
        if waiting:
            print("Waiting: " + "; ".join(waiting))
        return
    waiting = [item for item in state["tasks"] if item["status"] == "waiting"]
    if waiting:
        for item in waiting:
            print(f"Waiting {item['id']} | {item['note']}")
    else:
        print("No open tasks. Start a batch when you are ready.")


def commands() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "check-setup", "status", "next", "batch", "validate", "wait", "resume",
                 "complete", "import-metrics", "score"):
        command = sub.add_parser(name)
        command.add_argument("project", type=Path)
        if name == "init":
            command.add_argument("--mode", choices=("live", "simulation"), default="live")
        if name == "batch":
            command.add_argument("batch_id")
            command.add_argument("--size", type=int, default=10)
        if name in ("validate", "wait", "resume", "complete"):
            command.add_argument("task")
        if name == "wait":
            command.add_argument("reason")
        if name == "import-metrics":
            command.add_argument("input", type=Path)
            command.add_argument("--replace", action="store_true")
        if name == "score":
            command.add_argument("batch_id")
            command.add_argument("--platform", required=True)
            command.add_argument("--metric", required=True)
            command.add_argument("--age-hours", required=True, type=int)
            command.add_argument("--tolerance-hours", type=int, default=24)
            command.add_argument("--min-views", type=int, default=1)
    return parser


def execute(args: argparse.Namespace) -> None:
    root = args.project.resolve()
    command = args.command
    if command == "init":
        init(root, args.mode)
        print(f"Initialized {root} ({args.mode})")
        return
    if command == "check-setup":
        check_setup(root)
        return

    state = read_state(root)
    if command == "status":
        show_status(root, state)
    elif command == "next":
        show_next(root, state)
    elif command == "validate":
        item = get_task(state, args.task)
        validate_task(root, state, item)
        print(f"Required handoff fields present: {item['id']}")
    elif command == "score":
        print(score(root, state, args.batch_id, platform=args.platform,
                    metric=args.metric, age_hours=args.age_hours,
                    tolerance_hours=args.tolerance_hours, min_views=args.min_views))
    else:
        with lock(root):
            mutate(root, read_state(root), args)


def mutate(root: Path, state: dict, args: argparse.Namespace) -> None:
    if args.command == "import-metrics":
        count = import_metrics(root, state, args.input, replace=args.replace)
        print(f"Imported {count} measurement rows")
        return
    if args.command == "batch":
        add_batch(root, state, args.batch_id, args.size)
    else:
        item = get_task(state, args.task)
        if args.command == "complete":
            complete(root, state, item)
        elif args.command == "wait":
            checks = TaskChecks(root, state)
            current = item["status"] == "done" and not checks.stale(item)
            if item["status"] == "waiting" or current or checks.blocker(item) or not args.reason.strip():
                raise ValueError("Only a ready task can wait, with a specific reason.")
            item.update(status="waiting", note=args.reason.strip())
        elif args.command == "resume":
            if item["status"] != "waiting":
                raise ValueError("Only a waiting task can resume.")
            item.update(status="open", note="")
    save(root, state)
    print(f"{args.command}: {getattr(args, 'task', getattr(args, 'batch_id', ''))}")


def main() -> int:
    try:
        execute(commands().parse_args())
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
