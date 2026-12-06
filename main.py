#!/usr/bin/env python3
"""One Line, 2027 entry for make.fun.

Writes one sharp, bold sentence (1-200 characters) predicting something
about Bitcoin, gold or AI in 2027 to /output/entry.txt.

The call: gold breaks $5,000 in 2027. The mechanism is the central-bank
buying wave outrunning mine supply - the world's slowest, most boring
asset becomes the fast one, which is the twist: Bitcoin holders, used to
watching gold crawl, end up calling gold the fast one. One price figure,
one claim, no hedging.

The entry is a fixed string: deterministic, stdlib-only, no network, no
I/O beyond writing the output file.
"""

import os

ENTRY = (
    "Gold breaks $5,000 in 2027: central banks buy faster than miners "
    "can dig, and Bitcoin holders start calling gold the fast one."
)


def _output_path() -> str:
    # The house harness writes to /output/entry.txt; honour the same
    # overrides the kit documents for local runs.
    if "OUTPUT_PATH" in os.environ:
        return os.environ["OUTPUT_PATH"]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    # Gate guard: the house scorer rejects anything outside 1-200 chars,
    # so fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-200")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    out_path = _output_path()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify what landed on disk is byte-for-byte the entry we checked.
    with open(out_path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise SystemExit("written entry does not match ENTRY")


if __name__ == "__main__":
    main()
