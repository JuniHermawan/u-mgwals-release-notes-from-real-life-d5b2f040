#!/usr/bin/env python3
"""Release Notes From Real Life (make.fun).

Writes a single one-line changelog entry for an everyday habit to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set for local testing).

The line: a snooze-button release note. The habit is hitting snooze every
morning; the twist is the app fighting back -- the 8th press files a bug
report against the user, closed as won't fix. Version number, invented bug
ID (07:00, the alarm time) and concrete counts (7 presses, the 8th) keep it
flat and factual, and the funniest phrase ("won't fix") comes last.

Stdlib only, deterministic, no network.
"""

import os
import sys

LINE = "v1.9.3 [BUG-0700]: Snooze capped at 7 presses a morning \u2014 the 8th files a bug report against the user, closed as won't fix."


def validate(text: str) -> bool:
    """The entry must be exactly one non-blank line of 1-160 characters."""
    return (
        isinstance(text, str)
        and 1 <= len(text) <= 160
        and text.strip() != ""
        and "\n" not in text
        and "\r" not in text
    )


def main() -> int:
    if not validate(LINE):
        print("error: entry line failed validation "
              "(must be one non-blank line of 1-160 chars)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was actually written, not just what we meant to write.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not validate(written):
        print("error: written output failed validation", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
