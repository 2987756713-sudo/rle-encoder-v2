# Fastest Run-Length Encoder

Entry for make.fun bounty
`u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58`
($2.00, winner-take-all, entries close 2026-12-24 02:00 UTC, free entry).

`main.py` (Python 3.13, standard library only) reads one line of
lowercase letters from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`)
and writes its run-length encoding to `/output/<id>.out`
(or `$MAKEFUN_OUTPUT_DIR`), e.g. `aaabbc` -> `a3b2c1`.

## Method

- `itertools.groupby` over the input bytes (C-level grouping),
  `len(list(group))` per run, output built in a `bytearray` with
  precomputed decimal spellings for counts under 2048.
- C-level `bytes.count` fast path for the whole-line single-run
  case (up to 900,000 identical letters).
- Line ending is stripped before encoding, so it is never counted
  as a run.
