#!/usr/bin/env python3
"""Make the AI Judge Laugh — make.fun bounty entry.

Writes a single one-line joke about office life to /output/entry.txt.
Python 3 standard library only, no network, fully deterministic:
the same joke is written on every run.
"""

import os

JOKE = (
    "We held a meeting about having too many meetings, "
    "and the only action item was scheduling another one."
)


def main() -> None:
    text = JOKE.strip()
    if not text or len(text) > 200 or "\n" in text:
        raise ValueError("joke must be one line of 1 to 200 characters")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Guard: what was written must read back byte-identical and gate-clean.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 200, "entry must be 1 to 200 characters"
    assert written.strip() == written, "entry must not have surrounding whitespace"


if __name__ == "__main__":
    main()
