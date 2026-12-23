"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes one deterministic line naming Santa's backup reindeer to
/output/entry.txt. Standard library only, no inputs, no randomness:
every run produces exactly the same line.
"""

from pathlib import Path

LINE = (
    "Meet Understagdy, Santa's backup reindeer — knows Rudolph's "
    "whole route by heart, has flown it exactly never."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
