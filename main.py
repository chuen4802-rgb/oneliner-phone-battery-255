"""What Your Phone Battery Really Thinks of You — one-line entry.

Writes a single sentence, in the voice of a phone battery at 3%,
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, fully deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm at 3% because you watched 47 strangers organize their fridges "
    "while your leftovers hit day three, unlabeled and unclaimed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.endswith("."), "entry must be a single finished sentence"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
