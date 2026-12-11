"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human problem
(the morning alarm) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Error 0x000000SNOOZE: Alarm acknowledged, body declined the update "
    "and applied for five more minutes of sleep, indefinitely."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
