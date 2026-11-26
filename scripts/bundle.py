"""Build independently usable Codex skills from the suite source."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ".short-form-suite.json"
CHAIN_EXAMPLES = {"ideas": "idea", "hooks": "hook", "scriptwriting": "script"}
WRITING_ARCHIVE = {"references/source-guide.md", "references/source/module-09-full-text.txt"}
RETIRED = {
    "video-scriptwriting": WRITING_ARCHIVE,
    "short-form-growth": {"references/course-index.md"} |
    {name.replace("references/", "references/scriptwriting/", 1) for name in WRITING_ARCHIVE},
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def files(root: Path) -> dict[str, Path]:
    return {
        path.relative_to(root).as_posix(): path
        for path in root.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
        and not path.name.endswith(".pyc") and not path.name.startswith(".workflow")
        and path.name != MANIFEST
    }


def working_files(skill: Path) -> dict[str, Path]:
    return {name: path for name, path in files(skill).items()
            if name not in RETIRED.get(skill.name, set())}


def scope(contracts: dict, kind: str) -> dict:
    selected = {kind}
    pending = [kind]
    while pending:
        for upstream in contracts[pending.pop()].get("upstream", {}):
            if upstream not in selected:
                selected.add(upstream)
                pending.append(upstream)
    return {key: value for key, value in contracts.items() if key in selected}


def plan(root: Path, staging: Path, names: list[str]) -> dict[str, dict[str, Path]]:
    registry = json.loads((root / "shared/contracts.json").read_text(encoding="utf-8"))
    skills = {folder.name: folder for folder in (root / "skills").iterdir()
              if (folder / "SKILL.md").is_file()}
    requested = list(dict.fromkeys(names)) if names else sorted(skills)
    if unknown := set(requested) - set(skills):
        raise ValueError(f"Unknown skill: {', '.join(sorted(unknown))}")
    if not requested:
        raise ValueError("No source skills found.")
    packages = {}
    for name in requested:
        package = working_files(skills[name])
        if name == "short-form-growth":
            package["references/handoff-packets.json"] = root / "shared/contracts.json"
            package["scripts/check_handoff.py"] = root / "scripts/check_handoff.py"
            # Preserve established scriptwriting reference paths for existing links.
            for relative, path in working_files(skills["video-scriptwriting"]).items():
                if not relative.startswith("references/"):
                    continue
                text = path.read_text(encoding="utf-8").replace(
                    "../SKILL.md", "../specialists/video-scriptwriting/SKILL.md")
                text = text.replace("../assets/", "../specialists/video-scriptwriting/assets/")
                target = staging / "legacy-writing" / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8")
                package["references/scriptwriting/" + relative.removeprefix("references/")] = target
            for specialist, folder in skills.items():
                if specialist == name:
                    continue
                prefix = f"references/specialists/{specialist}/"
                package.update({prefix + relative: path
                                for relative, path in working_files(folder).items()})
                package[prefix + "references/contracts.json"] = root / "shared/contracts.json"
                package[prefix + "scripts/check_handoff.py"] = root / "scripts/check_handoff.py"
                if (kind := specialist.removeprefix("video-")) in CHAIN_EXAMPLES:
                    packet = f"{CHAIN_EXAMPLES[kind]}.json"
                    package[prefix + "examples/b2b-qa.json"] = (
                        root / "examples/b2b-qa-services/creative-chain" / packet)
            package.update({f"assets/project-template/{relative}": path
                            for relative, path in files(root / "shared/channel-template").items()})
            for case in (root / "examples").iterdir():
                package.update({f"examples/{case.name}/{relative}": path
                                for relative, path in files(case).items()})
        else:
            kind = name.removeprefix("video-")
            scoped = {"version": registry["version"],
                      "contracts": scope(registry["contracts"], kind)}
            contract = staging / f"{kind}.json"
            contract.write_text(json.dumps(scoped, indent=2) + "\n", encoding="utf-8")
            package["references/contracts.json"] = contract
            package["scripts/check_handoff.py"] = root / "scripts/check_handoff.py"
            if kind in CHAIN_EXAMPLES:
                packet = f"{CHAIN_EXAMPLES[kind]}.json"
                package["examples/b2b-qa.json"] = (
                    root / "examples/b2b-qa-services/creative-chain" / packet
                )
        packages[name] = package
    return packages


def preflight(destination: Path, package: dict[str, Path],
              legacy: Path | None) -> dict[str, str]:
    if destination.is_symlink() or destination.resolve().parent != destination.parent.resolve():
        raise ValueError(f"Skill path resolves outside its intended directory: {destination}.")
    if not destination.exists():
        return {}
    manifest = destination / MANIFEST
    if manifest.is_file():
        prior = json.loads(manifest.read_text(encoding="utf-8"))
    elif legacy is not None:
        if not (legacy / "SKILL.md").is_file():
            raise ValueError(f"Legacy coordinator missing SKILL.md: {legacy}.")
        prior = {relative: digest(path) for relative, path in files(legacy).items()
                 if relative in package}
    else:
        raise ValueError(f"Existing skill is unmanaged: {destination}. Choose a fresh target.")
    obsolete = set(prior) - set(package)
    if unexpected := obsolete - RETIRED.get(destination.name, set()):
        raise ValueError(f"Unrecognized retired files in {destination.name}: {sorted(unexpected)}.")
    retired = {relative: prior[relative] for relative in obsolete}
    for relative, expected in retired.items():
        verify_retired(destination, relative, expected)
    for relative, source in package.items():
        path = destination / relative
        if not path.resolve().is_relative_to(destination.resolve()) or path.is_symlink() or (
                               path.exists() and (not path.is_file()
                               or digest(path) not in (prior.get(relative), digest(source)))):
            raise ValueError(f"Local changes would be overwritten: {path}.")
    return retired


def verify_retired(destination: Path, relative: str, expected: str) -> Path:
    path = destination / relative
    if not path.resolve().is_relative_to(destination.resolve()) or path.is_symlink() or (
        path.exists() and (not path.is_file() or digest(path) != expected)
    ):
        raise ValueError(f"Retired file has local changes or is outside the skill: {path}.")
    return path


def write_file(target: Path, data: bytes) -> None:
    with NamedTemporaryFile(dir=target.parent, delete=False) as temporary:
        staged = Path(temporary.name)
    try:
        staged.write_bytes(data)
        staged.replace(target)
    finally:
        staged.unlink(missing_ok=True)


def write_package(destination: Path, package: dict[str, Path],
                  retired: dict[str, str] | None = None) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for relative, source in package.items():
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        hashes[relative] = digest(source)
        if not target.exists() or digest(target) != hashes[relative]:
            write_file(target, source.read_bytes())
    for relative, expected in (retired or {}).items():
        verify_retired(destination, relative, expected).unlink(missing_ok=True)
    write_file(destination / MANIFEST, (json.dumps(hashes, indent=2) + "\n").encode("utf-8"))


def build(root: Path, destination: Path, names: list[str], *,
          legacy: Path | None = None) -> list[str]:
    destination.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temporary:
        packages = plan(root, Path(temporary), names)
        retired = {name: preflight(destination / name, package,
                                   legacy if name == "short-form-growth" else None)
                   for name, package in packages.items()}
        for name, package in packages.items():
            target = destination / name
            if target.exists():
                write_package(target, package, retired[name])
            else:
                with TemporaryDirectory(dir=destination) as folder:
                    staged = Path(folder) / name
                    write_package(staged, package)
                    staged.rename(target)
    return list(packages)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--skill", action="append", default=[])
    parser.add_argument("--adopt-coordinator-from", type=Path,
                        help="Unchanged source of a previously installed coordinator.")
    args = parser.parse_args()
    try:
        for name in build(ROOT, args.destination.resolve(), args.skill,
                          legacy=args.adopt_coordinator_from):
            print(name)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
