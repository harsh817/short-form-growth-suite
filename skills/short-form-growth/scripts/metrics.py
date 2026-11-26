"""Import comparable performance snapshots and score a batch."""

import csv
from datetime import datetime, timezone
from io import StringIO
from math import isfinite
from pathlib import Path
from statistics import median

from project import atomic_write, publication_time

HEADER = ("video_id", "platform", "published_at", "observed_at", "views",
          "outcomes", "metric", "mode", "source")


def timestamp(text: str) -> datetime:
    moment = datetime.fromisoformat(text)
    if moment.tzinfo is None:
        raise ValueError("Timestamps must include UTC or a time-zone offset.")
    return moment.astimezone(timezone.utc)


def load_rows(path: Path, state: dict) -> list[dict[str, str]]:
    valid_ids = {video for batch in state["batches"].values() for video in batch}
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if tuple(reader.fieldnames or ()) != HEADER:
            raise ValueError(f"Expected CSV header: {','.join(HEADER)}")
        rows = []
        for row in reader:
            if None in row or any(value is None or not value.strip() for value in row.values()):
                raise ValueError(f"Missing or extra CSV values on line {reader.line_num}.")
            row = {key: value.strip() for key, value in row.items()}
            if row["video_id"] not in valid_ids or row["mode"] != state["mode"]:
                raise ValueError(f"Unknown video or wrong project mode on line {reader.line_num}.")
            published = timestamp(row["published_at"])
            observed = timestamp(row["observed_at"])
            views, outcomes = int(row["views"]), float(row["outcomes"])
            if observed < published or views < 0 or not isfinite(outcomes) or outcomes < 0:
                raise ValueError(f"Invalid time or measurement on line {reader.line_num}.")
            row.update(platform=row["platform"].lower(), metric=row["metric"].lower(),
                       published_at=published.isoformat(), observed_at=observed.isoformat(),
                       views=str(views), outcomes=format(outcomes, ".15g"))
            rows.append(row)
        return rows


def key(row: dict[str, str]) -> tuple[str, ...]:
    return tuple(row[name] for name in ("video_id", "platform", "metric", "observed_at"))


def check_live_origin(root: Path, row: dict[str, str]) -> None:
    if row["mode"] == "live":
        path = root / "videos" / row["video_id"] / "publish.md"
        if publication_time(path, row["platform"]) != timestamp(row["published_at"]):
            raise ValueError("Snapshot time differs from the verified actual publication time.")


def import_metrics(root: Path, state: dict, source: Path, *, replace: bool) -> int:
    destination = root / "analytics" / "metrics.csv"
    rows = {key(row): row for row in load_rows(destination, state)}
    incoming = load_rows(source, state)
    incoming_keys = set()
    changes = 0
    for row in incoming:
        check_live_origin(root, row)
        snapshot = key(row)
        if snapshot in incoming_keys:
            raise ValueError(f"Duplicate snapshot in import: {snapshot}")
        incoming_keys.add(snapshot)
        old = rows.get(snapshot)
        if old == row:
            continue
        if old and not replace:
            raise ValueError(f"Conflicting snapshot {snapshot}; review before --replace.")
        rows[snapshot] = row
        changes += 1
    origins = {}
    for row in rows.values():
        post = row["video_id"], row["platform"]
        previous = origins.setdefault(post, row["published_at"])
        if previous != row["published_at"]:
            raise ValueError(f"Inconsistent publication times for {post}.")
    if changes:
        output = StringIO(newline="")
        writer = csv.DictWriter(output, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows[snapshot] for snapshot in sorted(rows))
        atomic_write(destination, output.getvalue())
    return changes


def score(root: Path, state: dict, batch_id: str, *, platform: str, metric: str,
          age_hours: int, tolerance_hours: int, min_views: int) -> str:
    if batch_id not in state["batches"]:
        raise ValueError(f"Unknown batch: {batch_id}")
    if age_hours < 0 or tolerance_hours < 0 or min_views < 1:
        raise ValueError("Ages and tolerance must be nonnegative and minimum views at least one.")
    video_ids = state["batches"][batch_id]
    selected = {}
    unverified = {}
    for row in load_rows(root / "analytics/metrics.csv", state):
        video_id = row["video_id"]
        if video_id not in video_ids or row["platform"] != platform.lower() or (
            row["metric"] != metric.lower()
        ):
            continue
        try:
            check_live_origin(root, row)
        except (OSError, ValueError):
            unverified[video_id] = "verified actual publication time missing or mismatched"
            continue
        age = (timestamp(row["observed_at"]) - timestamp(row["published_at"])).total_seconds() / 3600
        distance = abs(age - age_hours)
        if distance > tolerance_hours:
            continue
        rank = (distance, age)
        if video_id not in selected or rank < selected[video_id][0]:
            selected[video_id] = (rank, row)
    results = []
    exclusions = []
    for video_id in video_ids:
        if video_id not in selected:
            exclusions.append(f"{video_id}: {unverified.get(video_id, 'no comparable snapshot')}")
            continue
        (_, age), row = selected[video_id]
        views, outcomes = int(row["views"]), float(row["outcomes"])
        if views < min_views:
            exclusions.append(f"{video_id}: {views} views below minimum")
            continue
        results.append((outcomes / views * 1000, video_id, views, outcomes, age))
    baseline = median(result[0] for result in results) if results else None
    baseline_text = f"{baseline:.3f}" if baseline is not None else "NA"
    lines = [f"mode={state['mode']} cohort={batch_id} platform={platform.lower()} "
             f"metric={metric.lower()} eligible={len(results)} of {len(video_ids)} "
             f"baseline={baseline_text} per 1000 views",
             "video_id,views,outcomes,per_1000_views,vs_cohort_median,age_hours"]
    for rate, video_id, views, outcomes, age in sorted(results, key=lambda result: (-result[0], result[1])):
        multiple = f"{rate / baseline:.3f}" if baseline else "NA"
        lines.append(f"{video_id},{views},{outcomes:g},{rate:.3f},{multiple},{age:.1f}")
    if exclusions:
        lines.append("Excluded: " + "; ".join(exclusions))
    return "\n".join(lines)
