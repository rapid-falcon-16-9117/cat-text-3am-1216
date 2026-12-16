"""Emit the cat's 3 a.m. text as entry.txt.

The destination directory comes from MAKEFUN_OUTPUT_DIR when the grader
sets it; otherwise the conventional /output mount is used.
"""

import os
from pathlib import Path

# The whole entry: one dry performance review, timestamped 3:04 a.m.
TEXT_FROM_THE_CAT = (
    "3:04 a.m. Quarterly review: lap attendance down 38%, "
    "dinner 11 minutes late twice. Improvement plan starts now, Greg."
)


def output_path() -> Path:
    """Resolve where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def deliver(message: str, target: Path) -> Path:
    """Write the message plus a trailing newline, creating parents."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(message + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


MAX_CHARACTERS = 120  # the competition's hard limit for the one line


def check_length(message: str) -> None:
    """Refuse to emit an over-limit line instead of failing grading."""
    if len(message) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(message)} characters; limit is {MAX_CHARACTERS}"
        )
    if "\n" in message:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_length(TEXT_FROM_THE_CAT)
    written = deliver(TEXT_FROM_THE_CAT, output_path())
    print(f"wrote {written} ({len(TEXT_FROM_THE_CAT)} characters)")


if __name__ == "__main__":
    main()
