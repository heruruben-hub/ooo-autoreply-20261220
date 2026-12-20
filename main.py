#!/usr/bin/env python3
"""Write a one-line out-of-office auto-reply entry.

SPDX-License-Identifier: MIT
"""

from pathlib import Path

ENTRY = (
    "I'm out of office until Monday — if it's urgent, "
    "please find someone who made the mistake of staying."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> None:
    validate(ENTRY)

    primary = Path("/output/entry.txt")
    fallback = Path("out/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        target = primary
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        target = fallback

    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise RuntimeError(f"read-back verification failed for {target}")

    print(ENTRY)
    print(f"{len(ENTRY)} characters -> {target}")


if __name__ == "__main__":
    main()
