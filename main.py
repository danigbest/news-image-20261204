#!/usr/bin/env python3
"""Entrypoint for the News Image 4 December 2026 entry.

Copies the poster (output/entry.png, shipped in this repository) to
$MAKEFUN_OUTPUT_DIR/entry.png and verifies the copy byte for byte.
Standard library only; no network; deterministic.
"""

import hashlib
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "output", "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    size = os.path.getsize(src)
    if size > 1048576:
        print("entry.png over the 1 MiB gate:", size, file=sys.stderr)
        return 1
    with open(src, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    shutil.copyfile(src, dst)
    with open(dst, "rb") as f:
        copied = hashlib.sha256(f.read()).hexdigest()
    if copied != digest:
        print("copy verification failed", file=sys.stderr)
        return 1
    print("entry.png", digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
