#!/usr/bin/env python3
"""The Smoke Alarm Knows — entry for the strangest gift tag bounty.

Writes one fictional Christmas gift tag (113 characters, within the
1-120 character gate) to entry.txt in MAKEFUN_OUTPUT_DIR, falling
back to /output when the variable is not set.
"""

import os
import sys

ENTRY = (
    "To: Dad. From: the smoke alarm. I know what you did to the "
    "2019 turkey—tell Mom yourself, or I go off at dessert."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError("entry must be 1-120 characters, not only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic publish: write a temp file in the same directory, flush it
    # to disk, set the final mode, then rename over entry.txt so a
    # reader never sees a partial file or the wrong permissions.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
