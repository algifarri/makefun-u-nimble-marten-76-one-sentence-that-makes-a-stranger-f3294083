"""One sentence that makes a stranger smile.

Deterministic, stdlib-only entry for the make.fun bounty
"One sentence that makes a stranger smile". Writes exactly one original
sentence (max 280 characters) to /output/entry.txt.
"""

import os

SENTENCE = (
    "You walk like someone who has survived every worst day so far and "
    "still opens doors for strangers \u2014 honestly, the rest of us are "
    "just trying to keep up with you."
)


def main() -> None:
    # Gate: exactly one sentence, 1-280 chars, no links, no wallet addresses.
    assert 1 <= len(SENTENCE) <= 280, "sentence must be 1-280 characters"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "one sentence only"
    assert "http" not in SENTENCE and "0x" not in SENTENCE, "no links or addresses"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
