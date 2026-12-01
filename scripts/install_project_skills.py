#!/usr/bin/env python3
"""Preview or install the portable QA skills into a chosen agent's project root."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import os
import shutil
import tempfile


SOURCE = Path(__file__).resolve().parents[1] / "skills"
ROOTS = {
    "workbuddy": ".workbuddy/skills", "trae": ".trae/skills", "kiro": ".kiro/skills",
    "qoder": ".qoder/skills", "copilot": ".github/skills", "cursor": ".cursor/skills", "opencode": ".opencode/skills",
    "claude": ".claude/skills", "gemini": ".gemini/skills", "codex": ".agents/skills",
}
STATE = ".qa-workbench-install.json"
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", ".pytest_cache")


def digest(directory):
    """Hash relative names and contents, so local edits, additions and removals are detected."""
    checksum = sha256()
    for path in sorted(directory.rglob("*")):
        relative = path.relative_to(directory)
        if any(IGNORE("", [part]) for part in relative.parts):
            continue
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink in skill: {path}")
        if path.is_file():
            checksum.update(os.fsencode(relative.as_posix()) + b"\0")
            checksum.update(sha256(path.read_bytes()).digest())
    return checksum.hexdigest()


def install(project, platform, apply, update):
    project = project.resolve(strict=True)
    if not project.is_dir():
        raise ValueError(f"Expected an existing project directory: {project}")
    root = project / ROOTS[platform]
    if root.resolve() != root:
        raise ValueError(f"Project skills path contains a symlink: {root}")
    if root == SOURCE or SOURCE in root.parents or root in SOURCE.parents:
        raise ValueError("Choose a project discovery directory outside the source skills tree")
    sources = {p.name: p for p in sorted(SOURCE.iterdir()) if (p / "SKILL.md").is_file()}
    if not sources:
        raise ValueError(f"No source skills found at {SOURCE}")

    def plan():
        registry = root / STATE
        if registry.is_symlink():
            raise ValueError(f"Unexpected symlink at {registry}")
        prior = json.loads(registry.read_text(encoding="utf-8")) if registry.exists() else {}
        if not isinstance(prior, dict) or any(not isinstance(v, str) for v in prior.values()):
            raise ValueError(f"Invalid installation state at {registry}")
        wanted = {name: digest(src) for name, src in sources.items()}
        actions = {}
        for name, fingerprint in wanted.items():
            dest = root / name
            if dest.is_symlink() or (dest.exists() and not dest.is_dir()):
                raise ValueError(f"Existing non-directory or symlink: {dest}")
            if not dest.exists():
                actions[name] = "install"
                continue
            current = digest(dest)
            if current == fingerprint:
                actions[name] = "current"
            elif update and prior.get(name) == current:
                actions[name] = "update"
            elif current == prior.get(name):
                raise ValueError(f"Managed older copy: {dest}. Preview again with --update.")
            else:
                raise ValueError(f"Conflicting or edited skill: {dest}. Reconcile it before installing.")
        return prior, wanted, actions

    prior, wanted, actions = plan()
    print(f"{'Apply' if apply else 'Preview'}: {platform} -> {root}")
    for name, action in actions.items():
        print(f"  {action:8} {name}")
    if not apply:
        return

    root.mkdir(parents=True, exist_ok=True)
    lock = root / ".qa-workbench-install.lock"
    # Lock only this host's discovery root. Recheck after locking to handle racing installers.
    lock.mkdir()
    try:
        prior, wanted, actions = plan()
        if all(action == "current" for action in actions.values()) and prior == {**prior, **wanted}:
            return
        with tempfile.TemporaryDirectory(dir=root, prefix=".qa-stage-") as scratch:
            temp = Path(scratch)
            installed, backups = [], []
            try:
                for name, action in actions.items():
                    if action == "current":
                        continue
                    stage = temp / name
                    shutil.copytree(sources[name], stage, ignore=IGNORE)
                    if digest(stage) != wanted[name]:
                        raise ValueError(f"Source changed while staging {name}; retry")
                    dest = root / name
                    if action == "update":
                        previous = temp / (name + ".previous")
                        if digest(dest) != prior[name]:
                            raise ValueError(f"Local skill changed while staging: {dest}")
                        dest.rename(previous)
                        backups.append((previous, dest))
                    stage.rename(dest)
                    installed.append(dest)
                # Commit the ownership record last. A failed copy never claims a partial install.
                record = temp / STATE
                record.write_text(json.dumps({**prior, **wanted}, sort_keys=True, indent=2) + "\n",
                                  encoding="utf-8")
                record.replace(root / STATE)
            except BaseException:
                for dest in reversed(installed):
                    dest.rename(temp / (dest.name + ".failed"))
                for previous, dest in reversed(backups):
                    previous.rename(dest)
                raise
    finally:
        lock.rmdir()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", choices=sorted(ROOTS), required=True)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--apply", action="store_true", help="write the previewed skill copies")
    parser.add_argument("--update", action="store_true", help="replace previously managed, unedited copies")
    args = parser.parse_args()
    try:
        install(args.project, args.platform, args.apply, args.update)
    except (OSError, ValueError) as error:
        parser.exit(1, f"qa-workbench install: {error}\n")


if __name__ == "__main__":
    main()
