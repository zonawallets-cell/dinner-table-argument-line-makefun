#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry (program/v1).

Writes one sharp, funny sentence arguing an unpopular food opinion to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure standard library only.
"""

import os
import sys

# The line: a real dinner-table flashpoint (salting before tasting),
# reframed as a fair review of the cook — everyone at the table,
# cook included, has a stake in it.
LINE = (
    "Salting your food before tasting it isn't rude \u2014 "
    "it's an honest review of the cook's seasoning."
)

MAX_CHARS = 180


def validate(line: str) -> None:
    """Enforce the sealed gate locally: UTF-8, 1-180 chars, one line,
    not whitespace-only."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no leading/trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    if not line.strip():
        raise ValueError("line must not be whitespace-only")
    line.encode("utf-8")  # raises if not encodable


def resolve_output_dir() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not out_dir:
        raise ValueError("MAKEFUN_OUTPUT_DIR is set but empty")
    return out_dir


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Write-verify: read back and check the file is byte-exact.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != (LINE + "\n").encode("utf-8"):
        raise IOError("entry.txt failed write-verify: bytes differ from LINE")


def main() -> int:
    validate(LINE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
