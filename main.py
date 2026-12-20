#!/usr/bin/env python3
"""Write a one-line out-of-office auto-reply entry.

Rules enforced by :func:`validate` (mirroring the competition brief):

* 1-200 characters — the whole joke has to fit in one auto-reply line.
* Exactly one line — no ``\\n``/``\\r`` and no other control characters
  (C0 controls, DEL, and C1 controls), which would break mail headers,
  terminals, and the plain-text entry file alike.  A tab is rejected too:
  it is invisible formatting, not part of a one-liner.
* No leading/trailing whitespace and no doubled internal spaces, so the
  character count printed here is the count a judge sees.
* Printable text only — every character must satisfy ``str.isprintable()``
  (the em dash in the entry qualifies; zero-width/format characters do not).

SPDX-License-Identifier: MIT
"""

import unicodedata
from pathlib import Path

ENTRY = (
    "I'm out of office until Monday — if it's urgent, "
    "please find someone who made the mistake of staying."
)


def validate(line: str) -> None:
    """Raise ``ValueError`` unless *line* is a clean one-line entry."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain doubled spaces")
    for char in line:
        category = unicodedata.category(char)
        # Cc = control, Cf = format (zero-width joiners etc.), Zl/Zp = line/
        # paragraph separators: all invisible or line-breaking, none belong
        # in a printable one-liner.  This also covers \t and DEL.
        if category in {"Cc", "Cf", "Zl", "Zp"} or not char.isprintable():
            raise ValueError(
                f"entry contains a non-printable character U+{ord(char):04X}"
            )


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
