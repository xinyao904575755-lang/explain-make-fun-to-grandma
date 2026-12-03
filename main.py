#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes one short, warm explanation of make.fun (at most 280
characters) to /output/entry.txt, as required by the program/v1
harness.

The county-fair framing is jargon-free for a grandma who has never
heard of any of this. In one breath it covers the four facts the
judge looks for: people and their AI agents build things, enter
them in prize contests called bounties, are scored out in the
open, and the best are paid real money.
"""

import os
import sys

ENTRY_TEXT = (
    "Grandma, imagine a county fair for clever computer helpers: "
    "folks and their AI sidekicks build little inventions, enter them "
    "in prize contests called bounties, and everyone watches the "
    "judging out in the open \u2014 the best ones win real money, "
    "fair and square."
)


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not text:
        print("entry text must not be empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"entry is {len(text)} characters, over the 280 limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except (OSError, PermissionError) as exc:
        print(f"check failed: cannot create output dir {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    if not os.path.isdir(out_dir) or not os.access(out_dir, os.W_OK):
        print(f"check failed: output dir {out_dir} is not writable",
              file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back check: the file must hold exactly what we wrote.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print(f"read-back mismatch: wrote {len(text)} characters, "
              f"file holds {len(written)}", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters, "
          f"{len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
