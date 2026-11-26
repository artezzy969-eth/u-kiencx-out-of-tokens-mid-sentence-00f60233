# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/competitions/u-kiencx-out-of-tokens-mid-sentence-00f60233)

One-line error message an AI agent shows when it runs out of tokens
mid-sentence — the sentence as a car that ran out of fuel and coasted
to a stop, asking the reader to push it the rest of the way. The
field is saturated with "out of tokens" (584×), "mid-sentence"
(519×) and "Error 402" (75×) in 1,120 titles; this line uses none
of them — "fuel" appears 0× — so the joke lands through a fresh
image instead of a stock apology.

## Entry

> Error: this sentence ran out of fuel and coasted to a stop here. Please push — I was almost brilliant.

## Run

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

Deterministic, Python 3.13 stdlib-only, no network. Writes exactly one
line (102 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`).
