#!/usr/bin/env python3
"""Publish a run bundle or refresh the Markdown index on the registry host."""

import argparse
from datetime import datetime, timezone
import fcntl
import filecmp
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

import yaml


def registry_path(explicit):
    if explicit or os.environ.get("SIMULATION_REGISTER"):
        return Path(explicit or os.environ["SIMULATION_REGISTER"]).expanduser().resolve()
    cwd = Path.cwd()
    for parent in (cwd, *cwd.parents):
        candidate = parent if parent.name == "simulation-register" else parent / "simulation-register"
        if (candidate / "RUNS.md").is_file():
            return candidate
    raise ValueError("Specify --registry for the first run or outside the indexed workspace.")


def cell(value):
    value = " ".join(str(value).splitlines())
    for marker in ("\\", "|", "[", "]", "*", "_", "`", "<", ">"):
        value = value.replace(marker, "\\" + marker)
    return value


def read_row(folder):
    run_id = folder.name
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", run_id):
        raise ValueError(f"Invalid run ID {run_id!r}. Use letters, digits, dots, hyphens or underscores.")
    lines = (folder / "run.md").read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"{run_id}/run.md needs YAML frontmatter.")
    metadata = yaml.safe_load("\n".join(lines[1:lines.index("---", 1)]))
    if not isinstance(metadata, dict):
        raise ValueError(f"{run_id}/run.md needs a metadata mapping.")
    for key in ("title", "project", "status"):
        if not isinstance(metadata.get(key), str) or not metadata[key].strip():
            raise ValueError(f"{run_id} requires a value for {key}.")
    commit = metadata.get("commit")
    if commit is not None and not re.fullmatch(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})", str(commit)):
        raise ValueError(f"{run_id} needs a full Git commit or null.")
    started = metadata.get("started_utc")
    if started is not None:
        stamp = datetime.fromisoformat(str(started).replace("Z", "+00:00"))
        if stamp.utcoffset() is None:
            raise ValueError(f"{run_id} needs a timezone for started_utc.")
        started = stamp.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    host = metadata.get("host") or "host unrecorded"
    location = f"{host}:{metadata['run_dir']}" if metadata.get("run_dir") else host
    archive_host = metadata.get("archive_host")
    if archive_host and archive_host != host:
        location += f" (archive on {archive_host})"
    revision = f"{str(commit)[:12]} ({metadata.get('tree') or 'unknown'})" if commit else "unrecorded"
    title = f"[{cell(metadata['title'])}](runs/{run_id}/run.md)"
    fields = (metadata["project"], started or "unrecorded", metadata["status"],
              metadata.get("key_parameters") or "see record", location, revision)
    return (started or "", run_id), "| " + " | ".join([title, *map(cell, fields)]) + " |"


def index_text(runs, addition):
    rows = [read_row(path.parent) for path in runs.glob("*/run.md") if not path.parent.name.startswith(".")]
    if addition and not (runs / addition.name).exists():
        rows.append(read_row(addition))
    rows.sort(reverse=True)
    lines = [
        "# Simulation runs", "",
        "| Run | Project | Started (UTC) | Status | Key parameters | Execution location | Source commit |",
        "|---|---|---|---|---|---|---|",
        *(row for _, row in rows),
    ]
    return "\n".join(lines) + "\n"


def bundle_files(folder):
    files = {}
    for path in folder.rglob("*"):
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise ValueError(f"Attach regular files or record their external locations: {path}")
        if path.is_file():
            files[path.relative_to(folder)] = path
    return files


def publish(bundle, runs):
    if runs.resolve().is_relative_to(bundle):
        raise ValueError("Pass a dedicated run bundle outside the register.")
    read_row(bundle)
    incoming = bundle_files(bundle)
    target = runs / bundle.name
    if target.exists():
        saved = bundle_files(target)
        if incoming.keys() == saved.keys() and all(
            filecmp.cmp(path, saved[name], shallow=False) for name, path in incoming.items()
        ):
            return
        raise ValueError(f"Run ID {bundle.name} already exists. Update its record or use a new attempt ID.")
    with tempfile.TemporaryDirectory(dir=runs, prefix=".incoming-") as staging:
        staged = Path(staging) / bundle.name
        shutil.copytree(bundle, staged)
        staged.rename(target)


def refresh(root, bundle, check):
    if bundle:
        root.mkdir(parents=True, exist_ok=True)
    # Hold the lock across discovery and replacement so concurrent jobs keep every row.
    directory = os.open(root, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        runs = root / "runs"
        if not bundle and not runs.is_dir():
            raise ValueError(f"No runs directory in {root}.")
        rendered = index_text(runs, bundle)
        index = root / "RUNS.md"
        current = index.is_file() and index.read_text(encoding="utf-8") == rendered
        if check and not current:
            raise ValueError(f"{index} needs a refresh.")
        if current and not bundle:
            return
        with tempfile.TemporaryDirectory(dir=root, prefix=".index-") as temp:
            draft = Path(temp) / "RUNS.md"
            draft.write_text(rendered, encoding="utf-8")
            if bundle:
                runs.mkdir(exist_ok=True)
                publish(bundle, runs)
            if not current:
                draft.replace(index)
    finally:
        os.close(directory)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, help="Register directory (or SIMULATION_REGISTER).")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--add", type=Path, metavar="BUNDLE", help="Copy a prepared run-ID directory.")
    action.add_argument("--check", action="store_true", help="Check the saved index without writing.")
    args = parser.parse_args()
    try:
        root = registry_path(args.registry)
        bundle = args.add.expanduser().resolve() if args.add else None
        refresh(root, bundle, args.check)
        print(root / "RUNS.md")
    except (OSError, ValueError, yaml.YAMLError) as error:
        parser.exit(1, f"register: {error}\n")


if __name__ == "__main__":
    main()
