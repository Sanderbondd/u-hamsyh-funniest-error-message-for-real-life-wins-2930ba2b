"""Funniest Error Message for Real Life -- make.fun entry.

Writes one single-sentence error message, complete with a realistic
error code, about an everyday human problem, to /output/entry.txt.

The joke: lost keys are the most universal everyday failure, and the
error code reads like a real system diagnostic (ERR_*_NOT_FOUND).
The punchline is a deadpan paradox -- the keys are exactly where you
left them, which is precisely why they are unfindable -- so the
funniest words land last, after the setup has earned them.
"""

import os

ENTRY = (
    "ERR_KEYS_NOT_FOUND: Your keys are exactly where you left them, "
    "which is precisely why you will never find them."
)

OUTPUT_PATH = "/output/entry.txt"

# Gates from the competition kit: one sentence, at most 25 words,
# 1 to 180 characters of UTF-8 text.
MAX_WORDS = 25
MAX_CHARS = 180


def check_entry(text: str) -> None:
    """Refuse to write an entry that would fail the scorer's gate."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} cap")
    # Exactly one sentence: a single terminal full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
