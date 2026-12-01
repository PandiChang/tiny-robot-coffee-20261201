"""Write the tiny robot coffee picture to the output directory, gate-checked.

Gate: /output/entry.png must be a whole PNG of at most 1024x1024
pixels and at most 1 MiB (1,048,576 bytes). After writing, the
output is re-read and compared byte-for-byte with the source.
Python 3 standard library only; no network.
"""

import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def main():
    src = Path(__file__).resolve().parent / "entry.png"
    raw = src.read_bytes()
    if len(raw) > MAX_BYTES:
        print("error: entry.png is %d bytes, gate allows %d" % (len(raw), MAX_BYTES), file=sys.stderr)
        return 1
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        print("error: entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", raw[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        print("error: entry.png is %dx%d, gate allows %dx%d" % (width, height, MAX_DIM, MAX_DIM), file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(raw)
    if target.read_bytes() != raw:
        print("error: output does not match entry.png", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
