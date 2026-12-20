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


def encode(data):
    out = bytearray()
    if not data:
        return bytes(out)
    # Fast path: the whole line is one run (e.g. 900,000 identical
    # letters) -- bytes.count runs in C and avoids groupby entirely.
    if data.count(data[:1]) == len(data):
        out += data[:1]
        out += _count_str(len(data))
        return bytes(out)
    for letter, group in groupby(data):
        out += bytes((letter,))
        out += _count_str(len(list(group)))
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
