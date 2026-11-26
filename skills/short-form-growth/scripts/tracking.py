"""Track the approved local inputs and outputs of a completed task."""
from hashlib import sha256
import json
from pathlib import Path

from project import get_task, sections, validate_task, verify_asset


class TaskChecks:
    def __init__(self, root: Path, state: dict) -> None:
        self.root = root
        self.state = state
        self.checked: dict[str, str] = {}

    def blocker(self, item: dict) -> str:
        if item["status"] == "done" and item["id"].endswith(":publish"):
            return ""
        for dependency in item["dependencies"]:
            upstream = get_task(self.state, dependency)
            if upstream["status"] != "done":
                return f"{dependency} is {upstream['status']}"
            if self.stale(upstream):
                return f"{dependency} needs recheck"
        return ""

    def historical(self, item: dict) -> bool:
        video, _, stage = item["id"].partition(":")
        if not video.startswith("V") or stage not in ("creative", "recording", "edit"):
            return False
        return any(task["id"] == f"{video}:publish" and task["status"] == "done"
                   for task in self.state["tasks"])

    def stale(self, item: dict) -> str:
        task_id = item["id"]
        if task_id not in self.checked:
            self.checked[task_id] = self._check(item)
        return self.checked[task_id]

    def _check(self, item: dict) -> str:
        try:
            validate_task(self.root, self.state, item)
            if blocked := self.blocker(item):
                return blocked
            prior = item.get("approved")
            if prior and self.approved(item) != prior:
                return "Approved input or output changed. Recheck it before reuse."
        except (OSError, ValueError) as error:
            return str(error)
        return ""

    def input_versions(self, item: dict) -> dict[str, str | None]:
        dependencies = [] if item["id"].endswith(":publish") else item["dependencies"]
        return {task_id: get_task(self.state, task_id).get("approved") for task_id in dependencies}

    def approved(self, item: dict) -> str:
        # Shared Markdown files are fingerprinted by the sections this stage owns.
        record = {"inputs": self.input_versions(item), "outputs": {}}
        outputs = record["outputs"]
        for relative, headings in item["outputs"].items():
            content = sections(self.root / relative)
            outputs[relative] = {heading: content[heading] for heading in headings}
            if self.state["mode"] != "live":
                continue
            for heading in ("Footage", "Export"):
                if heading in headings:
                    for path in verify_asset(self.root, relative, heading, content[heading]):
                        stat = path.stat()
                        outputs[str(path.relative_to(self.root))] = [stat.st_size, stat.st_mtime_ns]
        if item["id"].endswith(":creative"):
            folder = self.root / "videos" / item["id"].split(":")[0]
            for name in ("idea.json", "hooks.json", "script.json"):
                path = folder / name
                if path.is_file():
                    outputs[name] = json.loads(path.read_text(encoding="utf-8-sig"))
        return sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()
