#!/usr/bin/env python3
"""Resolve the Nox Plants checkouts and start Codex with their paths."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit


CHECKOUTS = {
    "ai-media": ("family-storybook/pipeline/production.py", None),
    "thistle_backend": ("static/plants.html", None),
    "thistlewick": ("AGENTS.md", "git@github.com:nickblum/thistlewick.git"),
    "hardware": ("AGENTS.md", "git@github.com:nickblum/hardware.git"),
    "terraball": (
        "docs/research/knowledge-data-contract.md",
        "git@github.com:nickblum/terraball.git",
    ),
}


def git_output(path, *args):
    result = subprocess.run(
        ["git", "-C", str(path), *args], text=True, capture_output=True
    )
    return result.stdout.strip() if result.returncode == 0 else ""


def remote_identity(url):
    """Compare ordinary SSH and HTTPS URLs without depending on transport."""
    if "://" not in url:
        url = re.sub(r"^([^/]+):", r"ssh://\1/", url, count=1)
    parsed = urlsplit(url)
    return parsed.hostname, parsed.path.strip("/").removesuffix(".git")


def local_config(root):
    config_file = root / ".plants.local.json"
    if not config_file.exists():
        return {}, {}

    config = json.loads(config_file.read_text(encoding="utf-8"))
    if not isinstance(config, dict) or config.keys() - {"paths", "sources"}:
        raise ValueError(".plants.local.json must contain paths and/or sources objects.")
    paths, sources = config.get("paths", {}), config.get("sources", {})
    for field, entries in (("paths", paths), ("sources", sources)):
        if not isinstance(entries, dict) or any(
            name not in CHECKOUTS or not isinstance(value, str) or not value.strip()
            for name, value in entries.items()
        ):
            raise ValueError(f".plants.local.json {field} must map checkout names to strings.")
    return paths, sources


def resolve_checkout(root, name, override, source_override, clone):
    marker, default_source = CHECKOUTS[name]
    if override is not None:
        candidates = [(root / Path(override).expanduser()).resolve()]
    else:
        candidates = [root.parent / name, root.parent.parent / name]

    for candidate in candidates:
        if not (candidate / marker).is_file():
            continue
        checkout_root = git_output(candidate, "rev-parse", "--show-toplevel")
        if not checkout_root or Path(checkout_root).resolve() != candidate.resolve():
            continue
        if override is None and default_source is not None:
            origin = git_output(candidate, "remote", "get-url", "origin")
            if remote_identity(origin) != remote_identity(default_source):
                continue
        return candidate.resolve()

    source = source_override or default_source
    if not clone or not source:
        hint = f'Set paths.{name} in .plants.local.json to reuse a checkout.'
        if not source:
            hint += f' Set sources.{name} to provide a source for --clone.'
        elif not clone:
            hint += ' Use --clone to clone from its configured source.'
        raise ValueError(f"No usable checkout found. {hint}")

    destination = candidates[0]
    if destination.exists() or destination.is_symlink():
        raise ValueError(
            f"{destination} is occupied. Choose another destination in paths.{name}."
        )
    subprocess.run(["git", "clone", "--", source, str(destination)], check=True)
    if not (destination / marker).is_file():
        raise ValueError(f"The cloned checkout lacks {marker}. Check its source at {destination}.")
    return destination.resolve()


def link_checkout(links, name, checkout):
    link = links / name
    if link.is_symlink():
        if link.resolve() == checkout:
            return
        link.unlink()
    elif link.exists():
        raise ValueError(f"{link} is occupied. Choose a free location for the generated link.")
    link.symlink_to(checkout, target_is_directory=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("setup", "codex"), nargs="?", default="setup")
    parser.add_argument("--clone", action="store_true", help="Clone missing checkouts.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        paths, sources = local_config(root)
        links = root / "repos"
        if links.is_symlink():
            raise ValueError("The generated repos directory must be a regular directory.")
        links.mkdir(exist_ok=True)
    except (OSError, ValueError) as error:
        print(f"Nox: {error}", file=sys.stderr)
        return 1

    checkouts = {}
    for name in CHECKOUTS:
        try:
            checkout = resolve_checkout(root, name, paths.get(name), sources.get(name), args.clone)
            link_checkout(links, name, checkout)
            checkouts[name] = checkout
            print(f"{name}: {checkout}", flush=True)
        except subprocess.CalledProcessError:
            print(f"{name}: Git clone failed. Check source access and retry.", file=sys.stderr)
        except (OSError, ValueError) as error:
            print(f"{name}: {error}", file=sys.stderr)

    if len(checkouts) != len(CHECKOUTS):
        return 1
    if args.action == "codex":
        command = ["codex", "--cd", str(root)]
        for checkout in checkouts.values():
            command.extend(("--add-dir", str(checkout)))
        try:
            os.execvp(command[0], command)
        except OSError as error:
            print(f"Nox: Could not start Codex. {error}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
