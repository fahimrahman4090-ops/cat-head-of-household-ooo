"""Cat's Out-of-Office — head of household.

Entry for make.fun bounty
``u-geanvitor1-cat-s-out-of-office-aa7fccc5``.

One line, built from three beats: the auto-reply framing, the cat's
self-important promotion while its human is on vacation, and a final
payoff tied to the one household event a cat actually schedules around.
Pure standard library; writes the line to ``/output/entry.txt``.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200

# The joke escalates by title, then lands on the feeder: the cat is not
# unavailable because of work, but because breakfast might happen.
OPENING = "Out of office: my human is on vacation,"
PROMOTION = "so I am now head of household, chief of the warm laundry,"
PAYOFF = "and unavailable until the automatic feeder makes its 6 a.m. mistake."


def build_entry() -> str:
    """Assemble the auto-reply exactly as it will be judged."""
    return " ".join((OPENING, PROMOTION, PAYOFF))


def validate(entry: str) -> None:
    """Fail loudly rather than submit a line the gate would reject."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows {MAX_CHARS}")
    if "vacation" not in entry:
        raise ValueError("auto-reply must keep the owner-on-vacation premise")


def main() -> None:
    entry = build_entry()
    validate(entry)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
