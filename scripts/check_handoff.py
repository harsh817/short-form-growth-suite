"""Validate a standalone handoff and, optionally, its upstream evidence chain."""
import argparse
import json
from pathlib import Path
from typing import Any


def read(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object in {path}.")
    return data


def nonempty(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    normalized = value.strip()
    return bool(normalized) and normalized.casefold() not in {"tbd", "todo", "unknown", "n/a"}


def check_fields(packet: dict, registry: dict) -> dict:
    if type(packet.get("version")) is not int or packet["version"] != registry["version"]:
        raise ValueError("Unsupported handoff version.")
    kind = packet.get("kind")
    if not isinstance(kind, str) or kind not in registry["contracts"]:
        raise ValueError(f"Unknown handoff kind: {kind}.")
    if packet.get("mode") not in ("live", "simulation"):
        raise ValueError("mode must be live or simulation.")
    if packet.get("status") not in ("draft", "needs_input", "ready"):
        raise ValueError("status must be draft, needs_input, or ready.")
    if not nonempty(packet.get("subject_id")):
        raise ValueError("subject_id must identify the video, channel or batch.")
    contract = registry["contracts"][kind]
    is_ready = packet["status"] == "ready"
    if is_ready:
        for field, field_type in contract["fields"].items():
            value = packet.get(field)
            valid = nonempty(value)
            if field_type == "list":
                valid = isinstance(value, list) and bool(value) and all(map(nonempty, value))
            if not valid:
                raise ValueError(f"{kind}.{field} requires a nonempty {field_type}.")
    elif not nonempty(packet.get("next_action")):
        raise ValueError("A draft or needs_input handoff requires next_action.")
    for field, choices in contract.get("choices", {}).items():
        value = packet.get(field)
        if not is_ready and value in (None, ""):
            continue
        if value not in choices:
            raise ValueError(f"{kind}.{field} must be one of: {', '.join(choices)}.")
    if not is_ready:
        return contract
    for field in contract.get("unique", []):
        if len(set(packet[field])) != len(packet[field]):
            raise ValueError(f"{kind}.{field} contains duplicate values.")
    if contract.get("opening_in_timeline"):
        _, separator, opening = packet["timeline"][0].partition(": ")
        if not separator or not opening.startswith(packet["spoken_hook"].strip()):
            raise ValueError("The first timeline beat must open with the selected spoken_hook.")
    return contract


def validate(packet: dict, registry: dict, upstream: list[dict] | None = None,
             *, require_ready: bool = False) -> None:
    contract = check_fields(packet, registry)
    if require_ready and packet["status"] != "ready":
        raise ValueError(f"Handoff is {packet['status']}: {packet['next_action']}")
    if upstream is None:
        return
    inputs = {}
    for source in upstream:
        check_fields(source, registry)
        if source["kind"] in inputs:
            raise ValueError(f"Duplicate upstream kind: {source['kind']}.")
        inputs[source["kind"]] = source
    for kind, rules in contract.get("upstream", {}).items():
        if kind not in inputs:
            if rules.get("optional", False):
                continue
            raise ValueError(f"{packet['kind']} is missing required upstream {kind}.")
        source = inputs[kind]
        for field in ("subject_id", "mode"):
            if packet[field] != source[field]:
                raise ValueError(f"{field} differs from upstream {kind}.")
        if packet["status"] != "ready":
            continue
        if source["status"] != "ready":
            raise ValueError(f"Upstream {kind} is {source['status']}.")
        for field in rules.get("match", []):
            if packet[field] != source[field]:
                raise ValueError(f"{field} differs from upstream {kind}.")
        for field in rules.get("subset", []):
            missing = set(packet[field]) - set(source[field])
            if missing:
                raise ValueError(f"{field} contains IDs missing from {kind}: {sorted(missing)}.")
        for field in rules.get("cover", []):
            absent = set(source[field]) - set(packet[field])
            if absent:
                raise ValueError(f"{field} drops required proof from {kind}: {sorted(absent)}.")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("--upstream", action="append", type=Path)
    parser.add_argument("--require-ready", action="store_true")
    parser.add_argument("--kind")
    parser.add_argument("--registry", type=Path, default=Path(__file__).resolve().parents[1]
                        / "references/contracts.json")
    args = parser.parse_args(argv)
    try:
        packet = read(args.packet)
        if args.kind and packet.get("kind") != args.kind:
            raise ValueError(f"Expected {args.kind}, received {packet.get('kind')}.")
        inputs = [read(path) for path in args.upstream] if args.upstream else None
        validate(packet, read(args.registry), inputs, require_ready=args.require_ready)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"{packet['kind']} {packet['subject_id']}: {packet['status']}")


if __name__ == "__main__":
    main()
