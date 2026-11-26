"""Project task graph and structural validation."""

from contextlib import contextmanager
from datetime import datetime
import json
from pathlib import Path
import re
import shutil
from tempfile import NamedTemporaryFile
from typing import Iterator
from urllib.parse import urlsplit

TEMPLATES = Path(__file__).resolve().parent.parent / "assets"
VIDEO = {
    "creative": {
        "brief.md": ("Goal", "Evidence", "Creative choices", "Hypothesis"),
        "script.md": ("Timeline", "Payoff", "CTA"),
        "production.md": ("Setup", "Shot list", "Edit direction"),
    },
    "recording": {"production.md": ("Footage",)},
    "edit": {"production.md": ("Export", "Review")},
    "publish": {"publish.md": ("Package", "Destination", "Published")},
}
PLACEHOLDER = re.compile(r"^\s*(?:<!--[\s\S]*?-->\s*)*$")
HEADING = re.compile(r"^## ([^\r\n]+)\s*$", re.MULTILINE)
END_BATCH = re.compile(r"batch-(\d{3})")


def atomic_write(path: Path, content: str) -> None:
    with NamedTemporaryFile(mode="w", encoding="utf-8", newline="",
                            dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(content)
        except OSError:
            file.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


@contextmanager
def lock(root: Path) -> Iterator[None]:
    path = root / ".workflow.lock"
    try:
        handle = path.open("x", encoding="utf-8")
    except FileExistsError:
        raise ValueError("Project already has a workflow writer (.workflow.lock).") from None
    try:
        with handle:
            handle.write("A local workflow command holds this lock.\n")
        yield
    finally:
        path.unlink(missing_ok=True)


def read_state(root: Path) -> dict:
    state = json.loads((root / "state.json").read_text(encoding="utf-8"))
    if state.get("version") != 1 or state.get("mode") not in ("live", "simulation"):
        raise ValueError("Unsupported project state. Expected version 1 and a valid mode.")
    return state


def task(task_id: str, dependencies: list[str], outputs: dict[str, tuple]) -> dict:
    return {"id": task_id, "dependencies": dependencies, "status": "open",
            "note": "", "outputs": outputs}


def video_tasks(root: Path, video_id: str, dependency: str, practice: bool) -> list[dict]:
    base = f"videos/{video_id}"
    folder = root / base
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "assets").mkdir(exist_ok=True)
    for template in (TEMPLATES / "templates/video").glob("*.md"):
        target = folder / template.name
        if not target.exists():
            shutil.copyfile(template, target)
    items = []
    for stage, files in VIDEO.items():
        if practice and stage == "publish":
            break
        item_id = f"{video_id}:{stage}"
        items.append(task(item_id, [dependency], {
            f"{base}/{name}": headings for name, headings in files.items()
        }))
        dependency = item_id
    return items


def seed(root: Path, mode: str) -> dict:
    state = {"version": 1, "mode": mode, "batches": {}, "tasks": []}
    items = state["tasks"]
    items.extend([
        task("setup", [], {"channel.md": (
            "Positioning", "Audience", "Outcome", "Platform", "Measurement", "Resources")}),
        task("research", ["setup"], {"research/summary.md": (
            "Watchlist", "References", "Evidence limits")}),
    ])
    videos = ["R001", "R002", "R003"]
    state["batches"]["first-reps"] = videos
    for video_id in videos:
        items.extend(video_tasks(root, video_id, "research", practice=True))
    items.append(task("first-reps:reflect", [f"{vid}:edit" for vid in videos],
                      {"research/first-reps.md": ("Three reps", "Changes for batch one")}))
    return state


def add_batch(root: Path, state: dict, batch_id: str, size: int = 10) -> None:
    match = END_BATCH.fullmatch(batch_id)
    if not match or not 1 <= int(match[1]) <= 999 or batch_id in state["batches"]:
        raise ValueError("Use a new sequential batch ID such as batch-001.")
    if not 1 <= size <= 10:
        raise ValueError("Batch size must be between 1 and 10.")
    number = int(match[1])
    previous = "first-reps:reflect" if number == 1 else f"batch-{number - 1:03}:review"
    if get_task(state, previous)["status"] != "done":
        raise ValueError(f"Complete {previous} before opening {batch_id}.")
    folder = root / "batches" / batch_id
    folder.mkdir(parents=True, exist_ok=True)
    for name in ("plan.md", "review.md"):
        target = folder / name
        if not target.exists():
            shutil.copyfile(TEMPLATES / "templates/batch" / name, target)
    existing = [int(vid[1:]) for ids in state["batches"].values() for vid in ids
                if re.fullmatch(r"V\d+", vid)]
    if (root / "videos").is_dir():
        existing.extend(int(path.name[1:]) for path in (root / "videos").iterdir()
                        if re.fullmatch(r"V\d+", path.name))
    last = max(existing, default=0)
    ids = [f"V{last + offset:03}" for offset in range(1, size + 1)]
    state["batches"][batch_id] = ids
    plan = f"{batch_id}:plan"
    state["tasks"].append(task(plan, [previous], {
        f"batches/{batch_id}/plan.md": ("Objective", "Pillars", "Slots", "Measurement"),
    }))
    for video_id in ids:
        state["tasks"].extend(video_tasks(root, video_id, plan, practice=False))
    state["tasks"].append(task(f"{batch_id}:review", [f"{vid}:publish" for vid in ids], {
        f"batches/{batch_id}/review.md": ("Cohort", "Score", "Interpretation", "Next batch"),
        "learnings/patterns.md": (batch_id,),
    }))


def get_task(state: dict, task_id: str) -> dict:
    for item in state["tasks"]:
        if item["id"] == task_id:
            return item
    raise ValueError(f"Unknown task: {task_id}")


def sections(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8-sig")
    matches = list(HEADING.finditer(text))
    names = [match[1].strip() for match in matches]
    if len(names) != len(set(names)):
        raise ValueError(f"Duplicate section heading in {path.name}.")
    return {
        name: text[match.end():matches[index + 1].start() if index + 1 < len(matches)
                                   else len(text)].strip()
        for index, (name, match) in enumerate(zip(names, matches))
    }


def verify_asset(root: Path, relative: str, section: str, body: str) -> list[Path]:
    directory = (root / relative).parent / "assets"
    paths = re.findall(r"^Path:\s*(.+)$", body, re.MULTILINE)
    if not paths:
        raise ValueError(f"{relative}: {section} needs a 'Path: assets/...' line.")
    assets = []
    for entry in paths:
        path = (directory.parent / entry.strip()).resolve()
        if (not path.is_relative_to(directory.resolve()) or not path.is_file()
                or path.stat().st_size == 0):
            raise ValueError(f"{relative}: {section} needs a nonempty file under assets/.")
        assets.append(path)
    return assets


def publication_time(path: Path, platform: str | None = None) -> datetime:
    body = sections(path).get("Published", "")
    blocks = re.split(r"(?=^Platform:)", body, flags=re.MULTILINE | re.IGNORECASE)
    if len(blocks) > 1:
        blocks = blocks[1:]
        if platform:
            blocks = [block for block in blocks
                      if block.partition("\n")[0].partition(":")[2].strip().lower()
                      == platform.lower()]
    error = f"{path.name}: supply the verified live post URL."
    for block in blocks:
        try:
            return live_timestamp(block, path.name)
        except ValueError as problem:
            error = str(problem)
    raise ValueError(error)


def live_timestamp(body: str, filename: str) -> datetime:
    status = re.search(r"^Status:\s*(.+)$", body, re.MULTILINE | re.IGNORECASE)
    url = re.search(r"^URL:\s*(https?://\S+)$", body, re.MULTILINE)
    if (status and status[1].strip().lower() != "live") or not url or not urlsplit(url[1]).hostname:
        raise ValueError(f"{filename}: supply the verified live post URL.")
    recorded = re.search(r"^Published at:[ \t]*(\S+)[ \t]*$", body, re.MULTILINE)
    try:
        moment = datetime.fromisoformat(recorded[1]) if recorded else None
    except ValueError:
        moment = None
    if moment is None or moment.utcoffset() is None:
        raise ValueError(f"{filename}: record the actual publication time with its offset.")
    return moment


def validate_task(root: Path, state: dict, item: dict) -> None:
    if item["id"].endswith(":creative"):
        video_id = item["id"].split(":")[0]
        validate_creative_packets(root, state["mode"], video_id)
    for relative, headings in item["outputs"].items():
        content = sections(root / relative)
        for heading in headings:
            body = content.get(heading, "")
            if PLACEHOLDER.fullmatch(body):
                raise ValueError(f"{relative}: fill the '{heading}' section.")
            if heading in ("Footage", "Export"):
                if state["mode"] == "live":
                    verify_asset(root, relative, heading, body)
                elif not body.startswith("SIMULATED:"):
                    raise ValueError(f"{relative}: label simulated {heading} with 'SIMULATED:'.")
            if heading == "Published":
                if state["mode"] == "live":
                    publication_time(root / relative)
                if state["mode"] == "simulation" and not body.startswith("SIMULATED:"):
                    raise ValueError(f"{relative}: label the publication simulation.")
        if item["id"].endswith(":plan"):
            batch_id = item["id"].split(":")[0]
            for video_id in state["batches"][batch_id]:
                if not re.search(rf"\b{video_id}\b", content["Slots"]):
                    raise ValueError(f"{relative}: Slots missing {video_id}.")


def validate_creative_packets(root: Path, mode: str, video_id: str) -> None:
    directory = root / "videos" / video_id
    names = ("idea.json", "hooks.json", "script.json")
    kinds = ("ideas", "hooks", "scriptwriting")
    paths = [directory / name for name in names]
    if not any(path.exists() for path in paths):
        return
    for path in paths:
        if not path.is_file():
            raise ValueError(f"{video_id}: complete packet chain requires {path.name}.")

    from check_handoff import read, validate

    registry = read(TEMPLATES.parent / "references" / "handoff-packets.json")
    idea, hook, script = packets = [read(path) for path in paths]
    for path, expected_kind, packet in zip(paths, kinds, packets):
        if packet.get("kind") != expected_kind:
            raise ValueError(f"{video_id}: {path.name} requires kind {expected_kind}.")
        if packet.get("subject_id") != video_id or packet.get("mode") != mode:
            raise ValueError(f"{path.name} must match the project video ID and mode.")
    validate(idea, registry, require_ready=True)
    validate(hook, registry, [idea], require_ready=True)
    validate(script, registry, [idea, hook], require_ready=True)


def complete(root: Path, state: dict, item: dict) -> None:
    from tracking import TaskChecks

    checks = TaskChecks(root, state)
    if item["status"] == "waiting" or checks.blocker(item):
        raise ValueError(f"Task is waiting or has unfinished dependencies: {item['id']}")
    validate_task(root, state, item)
    item.update(status="done", note="", approved=checks.approved(item))
    if not item["id"].endswith(":publish") or "approved_inputs" not in item:
        item["approved_inputs"] = {
            task_id: get_task(state, task_id).get("approved") for task_id in item["dependencies"]
        }
