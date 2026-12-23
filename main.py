"""Write one funny line about the New Year's resolution already broken.

Entry for the make.fun bounty "The Resolution I Already Broke:
One Funny Line". The program writes a single line of at most 160
characters to entry.txt inside MAKEFUN_OUTPUT_DIR (or /output).
"""

import os
from pathlib import Path

LINE = (
    "I resolved to wake at 5 a.m. and did, once, to cancel the "
    "5 a.m. alarm with the focus of a bomb disposal expert."
)


def output_path() -> Path:
    """Return where the entry text belongs in the sandbox."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    """Write the one funny line, creating the output folder if needed."""
    # The gate allows 1 to 160 characters; fail loudly rather than
    # ever shipping a line that the scorer would refuse.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
