"""Write the funniest one-line excuse for oversleeping to /output/entry.txt."""

import os

ENTRY = (
    "I did wake up, but my blanket served a court order banning mornings, "
    "and I had to respect the legal process."
)


# My reviser take: the gag lands because the blanket gets promoted from
# bedding to a legal authority, so staying in bed reads as civic duty
# rather than laziness -- the deadpan last clause sells that escalation.


def _word_count(text: str) -> int:
    """Count whitespace-separated words, as a sanity check on the line."""
    return len(text.split())


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    assert _word_count(ENTRY) >= 8, "entry should read as a full excuse"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
