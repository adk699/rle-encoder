"""Fast run-length encoder entry for make.fun bounty (Python 3.13, stdlib only).

Reads one line of lowercase letters from <input dir>/<id>.in and writes the
run-length encoding to <output dir>/<id>.out.  <input dir> / <output dir> come
from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when set, else /input and /output.
Each run of equal letters becomes the letter followed by its decimal length.
"""
import itertools
import os
import sys

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def encode(data):
    """Decode to str, groupby runs, join letter+count in one pass, encode once."""
    s = data.decode("ascii")
    if s.endswith("\n"):
        s = s[:-1]
        if s.endswith("\r"):
            s = s[:-1]
    if not s:
        return b""
    out = []
    append = out.append
    for c, g in itertools.groupby(s):
        append(c)
        append(str(len(list(g))))
    return "".join(out).encode("ascii")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    for name in names:
        case_id = name[:-3]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
            f.write(encode(data))


if __name__ == "__main__":
    main()
