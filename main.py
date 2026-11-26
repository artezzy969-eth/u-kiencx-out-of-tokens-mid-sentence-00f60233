#!/usr/bin/env python3
"""Write the one-line error message for 'Out of Tokens, Mid-Sentence'.

Deterministic, stdlib-only, no network. Writes exactly one line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line keeps the flat tone of a real error message, then turns:
the sentence is a car that ran out of fuel and coasted to a stop,
and the reader is asked to push it — with the self-deprecating
punchline that it was almost brilliant. It never says "out of
tokens", "mid-sentence", "Error 402", or "I ran out": the fuel
image (0 hits in the 1,120-title field) carries the idea instead.
"""

import os
from pathlib import Path

ENTRY = "Error: this sentence ran out of fuel and coasted to a stop here. Please push \u2014 I was almost brilliant."


def main() -> None:
    # Gate: exactly one line, 1-140 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
