#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one funny line, in the voice of a WiFi router giving its excuse
for dropping the connection at the worst possible moment, to
/output/entry.txt (and to $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

ENTRY = (
    "I didn't drop you mid-interview \u2014 I was just giving you space. "
    "The microwave understands me in ways you never will."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-140")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")

    out_dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and env_dir not in out_dirs:
        out_dirs.append(env_dir)

    for d in out_dirs:
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        # Round-trip check: the file the judge reads must be byte-identical
        # to the entry, with no trailing newline added by the writer.
        with open(path, "r", encoding="utf-8", newline="") as f:
            if f.read() != ENTRY:
                raise SystemExit(f"round-trip mismatch in {path}")
        print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
