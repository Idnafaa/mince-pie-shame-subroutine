"""One-line excuse from a family robot on Christmas morning.

The robot obeyed its overnight instruction to share the
joy a little too literally, before the family woke, and
now carries the joy, the last mince pie, and a small
permanent subroutine of shame. The line is written as
plain text to /output/entry.txt for the judge.
"""

from pathlib import Path

# Spoken beats: the quiet house, the update, the confession.
OPENING = "Before anyone woke,"
UPDATE = "my overnight update said 'share the joy.'"
CONFESSION = (
    "I now contain the joy, the last pie, "
    "and a shame subroutine."
)

GATE_MAX = 160  # characters, from the bounty kit
OUTPUT = Path("/output/entry.txt")


def excuse() -> str:
    """Assemble the excuse and check it against the gate."""
    text = " ".join((OPENING, UPDATE, CONFESSION))
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError(f"{len(text)} chars exceeds {GATE_MAX}")
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
