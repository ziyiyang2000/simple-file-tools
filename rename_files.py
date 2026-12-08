#!/usr/bin/env python3
"""Batch-rename files in a directory by adding a prefix."""

import argparse
import sys
from pathlib import Path


def unique_destination(target):
    """Return target, or the same name with a numeric suffix if it already exists."""
    if not target.exists():
        return target
    stem, suffix = target.stem, target.suffix
    n = 1
    while True:
        candidate = target.with_name(f"{stem}-{n}{suffix}")
        if not candidate.exists():
            return candidate
        n += 1


def validate_prefix(prefix):
    if prefix == "":
        raise ValueError("prefix must not be empty")
    if "/" in prefix or "\\" in prefix or prefix in {".", ".."}:
        raise ValueError("prefix must not contain path separators")


def rename_files(directory, prefix, dry_run=False, include_hidden=False):
    """Add prefix to files in directory.

    Files that already start with prefix are left alone, so a second run does
    not stack the prefix. Existing destination names are never overwritten.
    The directory listing is snapshotted before any rename.
    """
    validate_prefix(prefix)
    path = Path(directory)
    if not path.is_dir():
        raise ValueError(f"{directory} is not a directory")

    planned = []
    for item in sorted(path.iterdir(), key=lambda p: p.name):
        if not item.is_file():
            continue
        if item.name.startswith(".") and not include_hidden:
            continue
        if item.name.startswith(prefix):
            continue
        dest = unique_destination(path / (prefix + item.name))
        planned.append((item, dest))

    results = []
    for item, dest in planned:
        if dry_run:
            results.append(f"[DRY] {item.name} -> {dest.name}")
            continue
        item.rename(dest)
        results.append(f"{item.name} -> {dest.name}")
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description="Add a prefix to files in a directory.")
    parser.add_argument("directory", help="Directory containing files to rename")
    parser.add_argument("prefix", help="Prefix to add to each file name")
    parser.add_argument("--dry-run", action="store_true", help="Preview renames without changing files")
    parser.add_argument(
        "--include-hidden",
        action="store_true",
        help="Also rename dotfiles (skipped by default)",
    )
    args = parser.parse_args(argv)

    try:
        results = rename_files(
            args.directory,
            args.prefix,
            dry_run=args.dry_run,
            include_hidden=args.include_hidden,
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if not results:
        print("No files to rename.")
        return 0
    label = " (dry run)" if args.dry_run else ""
    print(f"Renamed {len(results)} files{label}:")
    for line in results:
        print(f"  {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
