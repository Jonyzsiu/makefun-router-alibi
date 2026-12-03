#!/usr/bin/env python3
"""The Router's Alibi.

Writes one excuse line, in the router's own voice, to
/output/entry.txt. Deterministic, no randomness, no network access.
"""

import os

LINE = (
    "Sorry I dropped you mid-sentence \u2014 I heard "
    "'can you hear me now?' and took it as a personal challenge."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, "entry line out of gate range"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
