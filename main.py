#!/usr/bin/env python3
"""news-image-20261126 v5 — "The World in One Day".

Emits the finished broadsheet (entry.png, 1024x1024) into the grader output
directory. The picture itself is baked into this repository as entry.png;
this program only copies those exact bytes out and proves the copy matches,
using nothing but the Python standard library.
"""

import hashlib
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
EXPECTED_SHA256 = "50fd578fb3d3b07649b540f7b42ea8dd1de460467690eb9b2527dfa8eafb7533"


def out_dir():
    return pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    payload = SOURCE.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        print("entry.png hash mismatch: got %s, expected %s" % (digest, EXPECTED_SHA256),
              file=sys.stderr)
        return 1
    target_dir = out_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(payload)
    check = hashlib.sha256(target.read_bytes()).hexdigest()
    if check != EXPECTED_SHA256:
        print("written copy hash mismatch: got %s" % check, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(payload), check))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
