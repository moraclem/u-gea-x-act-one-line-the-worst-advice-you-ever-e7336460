"""Write one line about the worst advice ever actually followed.

The hook is Aunt June's funeral fashion advice and the permanent
photographic cost of taking it: one scarlet blur in every burial photo.
"""

import os

LINE = (
    'Aunt June said "wear the red dress, funerals need cheering up," '
    "so I'm the only scarlet blur in every photo of Grandad's burial."
)


OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the one-line gate: 1-140 chars, non-whitespace, one line."""
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters")
    if not line.strip():
        raise ValueError("line must not be whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
