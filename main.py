#!/usr/bin/env python3
"""Write the Christmas tree's single, long-delayed complaint.

The entry is deliberately self-contained: one sentence, no input, and
no dependencies beyond Python's standard library.  The comedy is in
the accumulation of indignities before the final, practical request.
"""

from pathlib import Path


# Revised line: the lights complete the brief's star/ornaments/lights
# trio, while the cat and empty bowl keep the grievance personal.  The
# sentence saves its only request—and the joke—for the final clause.
LINE = (
    "At 6 a.m., after three weeks balancing a crooked star, 47 baubles, "
    "blinking lights and the cat over an empty water bowl, I have one "
    "request: next year, decorate Dad — he naps in my corner anyway."
)
MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the brief's one-line, 200-character gate."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )


def write_entry(line: str) -> Path:
    """Write to the grader path, falling back to a local output folder."""
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    last_error: OSError | None = None

    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(line + "\n", encoding="utf-8")
            return path
        except OSError as exc:  # Try the local fallback next.
            last_error = exc

    raise OSError("could not write entry.txt") from last_error


def main() -> None:
    validate(LINE)
    path = write_entry(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
