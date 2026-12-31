#!/usr/bin/env python3
"""Copy Rules/*.mdc onto matching copies under ~/src.

A dest file is a copy when it has the same filename as a Rules/ file and
either matches that file's description or still contains a long unique line
from the source body. Same-name files that fail both checks are skipped.
A dest file with uncommitted git edits is skipped.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

SKIP_DIR_NAMES = {".git", "node_modules", "vendor", "dist", "target"}


def repo_root() -> Path:
    # scripts/ -> skill -> skills -> .cursor -> repo
    return Path(__file__).resolve().parents[4]


def parse_description(text: str) -> str | None:
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    for line in text[3:end].splitlines():
        if line.startswith("description:"):
            return line.split(":", 1)[1].strip()
    return None


def body_markers(text: str) -> list[str]:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        body = text[end + 4 :] if end >= 0 else text
    else:
        body = text
    markers = []
    for line in body.splitlines():
        stripped = line.strip()
        if len(stripped) >= 40:
            markers.append(stripped)
    return markers


def is_copy(dest_text: str, source_text: str) -> bool:
    source_desc = parse_description(source_text)
    dest_desc = parse_description(dest_text)
    if source_desc and dest_desc and source_desc == dest_desc:
        return True
    # Description can drift after a source edit. A long source line still
    # identifies an old copy. Require one marker so a renamed local rule
    # with the same filename is left alone.
    for marker in body_markers(source_text):
        if marker in dest_text:
            return True
    # Old copies still carry the previous constitution lines after this
    # repo drops a section. Keep the stable opening sentence as a fallback.
    if "Clanker = agent. Meat Bag = human who lives with the result." in dest_text:
        return "Clanker = agent. Meat Bag = human who lives with the result." in source_text
    if "This repo opts in to frequent commits." in dest_text:
        return "This repo opts in to frequent commits." in source_text
    return False


def git_root(path: Path) -> Path | None:
    for parent in [path.parent, *path.parents]:
        if (parent / ".git").exists():
            return parent
    return None


def dest_is_dirty(dest: Path) -> bool:
    root = git_root(dest)
    if root is None:
        return False
    result = subprocess.run(
        ["git", "-C", str(root), "status", "--porcelain", "--", str(dest)],
        check=False,
        capture_output=True,
        text=True,
    )
    return bool(result.stdout.strip())


def iter_rule_files(src_root: Path, names: set[str], config_root: Path):
    for dirpath, dirnames, filenames in os.walk(src_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIR_NAMES]
        path = Path(dirpath)
        if config_root in path.parents or path == config_root:
            dirnames[:] = []
            continue
        if path.name != "rules" or path.parent.name != ".cursor":
            continue
        for name in filenames:
            if name in names:
                yield path / name


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--src-root",
        type=Path,
        default=None,
        help="Folder that holds consumer projects. Default: ~/src.",
    )
    args = parser.parse_args()

    config_root = repo_root()
    rules_dir = config_root / "Rules"
    src_root = (args.src_root or (Path.home() / "src")).expanduser().resolve()
    if not src_root.is_dir():
        print(f"missing src root: {src_root}", file=sys.stderr)
        return 1
    sources = {p.name: p for p in rules_dir.glob("*.mdc")}
    if not sources:
        print("no Rules/*.mdc files", file=sys.stderr)
        return 1

    updated = 0
    skipped = 0
    current = 0
    dirty = 0

    for dest in sorted(iter_rule_files(src_root, set(sources), config_root)):
        source_path = sources[dest.name]
        source_bytes = source_path.read_bytes()
        dest_bytes = dest.read_bytes()
        source_text = source_bytes.decode("utf-8")
        dest_text = dest_bytes.decode("utf-8")
        rel = dest.relative_to(src_root)
        dest_norm = dest_text.replace("\r\n", "\n")
        source_norm = source_text.replace("\r\n", "\n")
        if dest_norm == source_norm:
            print(f"current  {rel}")
            current += 1
            continue
        if not is_copy(dest_norm, source_norm):
            print(f"skip     {rel}")
            skipped += 1
            continue
        if dest_is_dirty(dest):
            print(f"dirty    {rel}")
            dirty += 1
            continue
        print(f"{'would   ' if args.dry_run else 'update  '} {rel}")
        if not args.dry_run:
            dest.write_bytes(source_bytes)
        updated += 1

    print(f"updated={updated} current={current} skipped={skipped} dirty={dirty}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
