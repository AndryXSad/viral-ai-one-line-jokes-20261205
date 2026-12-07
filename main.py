"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke as plain text to /output/entry.txt.

Design: the joke is self-referential. It sets up the familiar scene of
asking an AI for a joke, then the punchline lands on the one thing the
reader is holding in their hand right now: the sentence itself, sold to
them for the exact $2 prize this bounty pays. The twist is that the
product being sold *is* the joke, so the setup and the punchline are the
same line — a true observation about AI services charging for words, with
a surprise that only works because the reader is reading it here.
"""

import os
from pathlib import Path

JOKE = (
    "I asked an AI to write the funniest one-line joke ever, "
    "and it charged me $2 for this sentence."
)


def main() -> None:
    # One line, at most 280 characters, not only whitespace.
    assert JOKE == JOKE.strip(), "joke must not have leading/trailing whitespace"
    assert "\n" not in JOKE, "joke must be a single line"
    assert 1 <= len(JOKE) <= 280, f"joke must be 1-280 characters, got {len(JOKE)}"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(JOKE + "\n", encoding="utf-8")
    # Read-back: the file the grader reads must be exactly the joke.
    assert out_path.read_text(encoding="utf-8") == JOKE + "\n", "entry.txt mismatch"


if __name__ == "__main__":
    main()
