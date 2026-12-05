#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one original line to /output/entry.txt: the pettiest thing a
piece of software has ever done to a person.

Deterministic: no input, no network, no randomness, no clock. The
same bytes are written on every run.
"""

LINE = "The printer nails the test page, then jams on my boarding pass."


def validate(line: str) -> None:
    """Check the line meets the contest shape before it is written.

    Rules: non-blank, a single line, 1-140 characters.
    Raises SystemExit with a clear message on the first failing rule.
    """
    if not line or not line.strip():
        raise SystemExit("line must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"line must be 1-140 characters, got {len(line)}")


def main() -> None:
    validate(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
