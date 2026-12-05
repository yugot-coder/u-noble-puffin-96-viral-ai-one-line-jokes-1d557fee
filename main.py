#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry program (program/v1).

Writes a single original one-line joke about AI to /output/entry.txt.
Standard library only; no network, no third-party imports.
"""

import os

JOKE = (
    "I told the AI I was afraid of being replaced, and it said, "
    "'Relax \u2014 I'm only trained on people who already were.'"
)


def main() -> None:
    joke = JOKE.strip()
    assert "\n" not in joke, "entry must be a single line"
    assert 1 <= len(joke) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(joke)
    # Verify what was actually written: re-read the file and re-check the
    # gate against the on-disk bytes, so a write/encoding fault fails loudly
    # instead of shipping an entry the gate would refuse.
    with open(out_path, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    assert written == joke, "written entry differs from the validated joke"
    assert written.strip(), "entry must not be only white space"
    assert "\n" not in written and "\r" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 280, "entry must be 1-280 characters"


if __name__ == "__main__":
    main()
