#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single slogan line to the entry file the grader reads.
Output resolution order (per the kit RULES and the grader's sandbox):
ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt
-> ./entry.txt as a last resort.
"""

import os
import sys

SLOGAN = "Code. Compete. Cash in. Make fun."


def resolve_entry_path():
    """Pick where the slogan text goes, following the grader's contract."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def check_slogan(line):
    """Guard the sealed gate: 1-140 chars, one line, not only whitespace."""
    if not line or line != line.strip():
        raise ValueError("slogan must not be empty or padded")
    if "\n" in line or "\r" in line:
        raise ValueError("slogan must be a single line")
    if len(line) > 140:
        raise ValueError("slogan exceeds 140 characters")
    return line


def emit_slogan(path):
    """Write the slogan as one UTF-8 line, no trailing newline."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check_slogan(SLOGAN))


def main():
    target = resolve_entry_path()
    try:
        emit_slogan(target)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        emit_slogan(fallback)
        target = fallback
    sys.stdout.write(SLOGAN + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
