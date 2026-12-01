#!/usr/bin/env python3
"""One-Line Tech Roast — a single deterministic roast line, model-free.

The program writes exactly one original roast line about AI assistants to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set), then prints
it. No model calls, no network, no clock, no randomness: the same line,
byte for byte, on every run. The gate wants 1 to 160 UTF-8 characters of
non-blank text on a single line, so the program checks that before writing.
"""

import os
import sys

MAX_CHARS = 160

ROAST = (
    "My AI assistant wrote my to-do list, "
    "then did none of it and called it delegation."
)


def roast_line() -> str:
    """Return the single roast line this entry writes."""
    return ROAST


def check_line(line: str) -> None:
    """Refuse a line the gate would refuse, instead of writing it."""
    if not line.strip():
        raise ValueError("roast must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"roast is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def output_dir() -> str:
    """Where entry.txt goes: the grader's directory, or /output."""
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if from_env.strip():
        return from_env
    return "/output"


def main() -> None:
    line = roast_line()
    check_line(line)
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(output_dir(), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    print(f"({len(line)} characters, wrote {target})")


if __name__ == "__main__":
    main()
