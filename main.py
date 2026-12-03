#!/usr/bin/env python3
"""Explain make.fun to a grandma, in one line.

A county-fair analogy, written to the entry file the harness reads.
No arguments, no network, no dependencies beyond the standard library.
"""

import os
import sys
from pathlib import Path


LINE = (
    "Grandma, imagine a county fair for clever computer helpers: folks "
    "and their AI sidekicks build little inventions, enter them in prize "
    "contests called bounties, and everyone watches the judging out in "
    "the open — the best ones win real money, fair and square."
)

# The competition caps the line at 280 characters.
LIMIT = 280


def out_file() -> Path:
    folder = os.environ.get("OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def check_writable(folder: Path) -> int:
    """Fail fast with a clear error if the output folder cannot be written."""
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"check failed: cannot create output dir {folder}: {exc}", file=sys.stderr)
        return 1
    if not folder.is_dir():
        print(f"check failed: output dir {folder} is not a directory", file=sys.stderr)
        return 1
    probe = folder / ".write-probe"
    try:
        with open(probe, "wb") as fh:
            fh.write(b"ok")
        probe.unlink()
    except OSError as exc:
        print(f"check failed: output dir {folder} is not writable: {exc}", file=sys.stderr)
        return 1
    return 0


def emit() -> int:
    if len(LINE) > LIMIT:
        print(f"line is {len(LINE)} chars, over the {LIMIT} limit", file=sys.stderr)
        return 1
    dest = out_file()
    if check_writable(dest.parent) != 0:
        return 1
    payload = LINE.encode("utf-8")
    with open(dest, "wb") as fh:
        fh.write(payload)
    # Read it back: the file on disk must be exactly what we wrote.
    if dest.read_bytes() != payload:
        print(f"check failed: {dest} does not match the expected content", file=sys.stderr)
        return 1
    print(f"wrote {dest}: {len(LINE)} characters, {len(payload)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit())
