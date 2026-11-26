#!/usr/bin/env python3
"""Write the make.fun entry for u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85.

One single-line safety warning label that should come printed on every
human being. Python 3.13 stdlib only, no network, deterministic: the exact
same bytes are written to /output/entry.txt on every run.
"""

import os

ENTRY = (
    "WARNING: This human contains opinions formed in under three seconds "
    "and will defend them for the rest of its natural life."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry length {len(text)} outside 1..160")
    if not text.strip():
        raise SystemExit("entry is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
