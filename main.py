"""Write the funniest one-line excuse for oversleeping to /output/entry.txt."""

import os

ENTRY = (
    "I did wake up, but my blanket served a court order banning mornings, "
    "and I had to respect the legal process."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
