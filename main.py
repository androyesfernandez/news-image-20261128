#!/usr/bin/env python3
"""news-image-20261128 — sum up Saturday 28 November 2026 in one image.

The program copies the bundled poster (entry.png, drawn for this competition)
to /output/entry.png. Standard library only; no network; deterministic: the
same bytes are written on every run.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def _png_size(path: Path) -> tuple[int, int] | None:
    """Width and height from a PNG's IHDR, or None when it is not a PNG."""
    head = path.read_bytes()[:33]
    if len(head) < 29 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return (int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big"))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT_DIR / "entry.png")
    # The gate refuses a picture past its limits, not this program; name each
    # limit entry.png is past on stderr so a local run shows it before submit.
    size = SRC.stat().st_size
    dims = _png_size(SRC)
    if size > MAX_BYTES:
        print(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})", flush=True)
    if dims is None:
        print("picture: entry.png is not a PNG", flush=True)
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_SIDE}x{MAX_SIDE})", flush=True)


if __name__ == "__main__":
    main()
