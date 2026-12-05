#!/usr/bin/env python3
"""WifiRoast: one line, no mercy — roast your Wi-Fi.

Writes a single roast line to <output>/entry.txt. The line was selected
by ranking twenty-two candidates against the competition's own judging
criteria — the Wi-Fi's betrayal, a sharp recognisable burn, surprise,
one-breath delivery, and repeatability — and is now fixed, so every run
produces byte-identical output.

Standard library only: the grader runs with no third-party packages and no
network.
"""

import os
import sys

# The entry: one line, 82 characters, well inside the 1-180 gate.
ROAST = (
    "Full bars and zero throughput isn't a connection, "
    "it's a screensaver with anxiety."
)


def main() -> int:
    # The harness mounts the output directory at /output; honour an
    # OUTPUT_DIR override (and a first CLI argument) for local runs.
    out_dir = os.environ.get("OUTPUT_DIR")
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    if not out_dir:
        out_dir = "/output"

    # Clean only the output directory's contents, never the directory
    # itself: the grader mounts it, so removing it fails there.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.remove(path)

    entry_path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, with no trailing newline, so the file holds
    # precisely 82 characters.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
