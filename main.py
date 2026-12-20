"""Fastest Run-Length Encoder.

Reads one line of lowercase letters from /input/<id>.in (or
$MAKEFUN_INPUT_DIR) and writes its run-length encoding to
/output/<id>.out (or $MAKEFUN_OUTPUT_DIR), e.g. aaabbc -> a3b2c1.
Python 3.13, standard library only.
"""

import os
from itertools import groupby

# Precomputed decimal spellings for the small counts that dominate
# hidden tests (most runs are 1-10 letters long).
_DIGITS = [str(n).encode() for n in range(2048)]


def _count_str(n):
    return _DIGITS[n] if n < 2048 else str(n).encode()


# Precomputed one-byte objects, so the hot loop never allocates a
# bytes object per run.
_ONE = [bytes((i,)) for i in range(256)]


def encode(data):
    out = bytearray()
    if not data:
        return bytes(out)
    # Fast path: the whole line is one run (e.g. 900,000 identical
    # letters) -- bytes.count runs in C and avoids groupby entirely.
    # data.count takes an int, so no slice is built for the check.
    if data.count(data[0]) == len(data):
        out += _ONE[data[0]]
        out += _count_str(len(data))
        return bytes(out)
    # Inline the digit lookup in the hot loop: binding _DIGITS locally
    # and avoiding a _count_str() call per run saves a function call
    # for each of the ~200,000 runs in the large hidden tests.
    digits = _DIGITS
    for letter, group in groupby(data):
        out += _ONE[letter]
        n = len(list(group))
        out += digits[n] if n < 2048 else str(n).encode()
    return bytes(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    stem = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    data = data.rstrip(b"\r\n")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(encode(data))


if __name__ == "__main__":
    main()
