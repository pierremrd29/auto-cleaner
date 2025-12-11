#!/usr/bin/env python3
"""
auto-cleaner: minimal, universal cleaner helper.

By default it ONLY scans and reports:
- how many temporary files were found
- how much space they use

Optional: with --delete, it will ask for confirmation
before deleting anything.
"""

import os
import argparse
from pathlib import Path
from typing import List, Tuple

TEMP_EXTENSIONS = (".tmp", ".log", ".cache")
TEMP_SUFFIXES = ("~",)


def find_temp_files(root: Path) -> List[Path]:
    """Recursively list temporary files under root."""
    candidates: List[Path] = []

    for path in root.rglob("*"):
        if not path.is_file():
            continue

        name = path.name

        if name.endswith(TEMP_EXTENSIONS):
            candidates.append(path)
            continue

        if any(name.endswith(suffix) for suffix in TEMP_SUFFIXES):
            candidates.append(path)
            continue

    return candidates


def summarize(files: List[Path]) -> Tuple[int, int]:
    """Return (count, total_size_bytes)."""
    total_size = 0
    for f in files:
        try:
            total_size += f.stat().st_size
        except OSError:
            # File may have disappeared between scan and stat
            continue
    return len(files), total_size


def human_size(num_bytes: int) -> str:
    """Convert bytes to a human-readable string."""
    units = ["B", "KB", "MB", "GB", "TB"]
    size = float(num_bytes)
    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} PB"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scan a directory for temporary files and optionally delete them."
    )
    parser.add_argument(
        "path",
        type=str,
        help="Directory to scan (e.g. . or /tmp or ~/Downloads)",
    )
    parser.add_argument(
        "--delete",
        action="store_true",
        help="If set, ask for confirmation before deleting found files.",
    )

    args = parser.parse_args()
    root = Path(os.path.expanduser(args.path)).resolve()

    if not root.exists() or not root.is_dir():
        print(f"[error] {root} is not a valid directory.")
        return

    print(f"[info] Scanning: {root}")
    temp_files = find_temp_files(root)
    count, total_size = summarize(temp_files)

    print(f"[result] Found {count} temporary file(s).")
    print(f"[result] Total size: {human_size(total_size)}")

    if not temp_files:
        return

    print("\nSample files:")
    for f in temp_files[:10]:
        print(f"  - {f}")
    if count > 10:
        print(f"  ... and {count - 10} more file(s).")

    if not args.delete:
        print("\n[info] Run again with --delete to remove these files.")
        return

    confirm = input(
        "\nAre you sure you want to DELETE all these files? [yes/NO] "
    ).strip().lower()

    if confirm != "yes":
        print("[info] Aborted, no file deleted.")
        return

    deleted = 0
    failed = 0
    for f in temp_files:
        try:
            f.unlink()
            deleted += 1
        except OSError:
            failed += 1

    print(f"\n[done] Deleted {deleted} file(s).")
    if failed:
        print(f"[warn] Failed to delete {failed} file(s).")


if __name__ == "__main__":
    main()
