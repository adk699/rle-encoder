# rle-encoder

Fastest Run-Length Encoder — make.fun bounty entry.

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/adk699/rle-encoder/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/adk699/rle-encoder/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Bounty page: https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58

## What it does

`main.py` reads one line of lowercase letters `a`–`z` (1 to 900,000 letters,
ending in a line feed) from `<MAKEFUN_INPUT_DIR or /input>/<id>.in` and writes
its run-length encoding to `<MAKEFUN_OUTPUT_DIR or /output>/<id>.out`.

Every maximal run of the same letter becomes that letter followed by the run's
length in decimal, with no separators and no leading zeros; a run of length one
is written with a count of 1.

- `aaabbc` → `a3b2c1`
- `abcd` → `a1b1c1d1`
- `zzzzzzzzzz` → `z10`
- `abba` → `a1b2a1`

## Implementation

Python 3.13, standard library only, run as `python3 -P -s main.py`.

- The whole input file is read in one binary read.
- A trailing LF (or CR LF) is stripped before encoding.
- A hand-written byte loop finds each run and appends the letter and its
  decimal length to a list, joined in one pass.
- The answer is written to the output file in one write.
- `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` are honoured when set; otherwise
  `/input` and `/output` are used.

## License

MIT — see `LICENSE`.
