#!/usr/bin/env python3
"""Snowman waiting in line for hot coffee: emit the approved image + caption.

The picture ships as base64 text (entry_data.b64) beside this file so the
repository stays plain-text friendly; at run time we decode it back to the
exact bytes that were approved and write entry.png plus the caption.
Only the Python standard library is used.
"""

import base64
import os
import sys
from pathlib import Path

CAPTION = "Third in line. The puddle was winning."
MAX_CAPTION = 160
DATA_NAME = "entry_data.b64"


def check(text):
    """Guard the caption against paste accidents before anything is written."""
    if not text or text != text.strip():
        raise ValueError("caption must be non-empty without edge whitespace")
    if "\n" in text:
        raise ValueError("caption must stay on one line")
    if "  " in text:
        raise ValueError("caption must not contain double spaces")
    if len(text) > MAX_CAPTION:
        raise ValueError(f"caption exceeds {MAX_CAPTION} characters")


def destination():
    """Where the grader expects the entry files to land."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(out_dir, name, payload):
    """Write atomically: temp file in the same directory, then rename."""
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / (name + ".tmp")
    tmp.write_bytes(payload)
    tmp.replace(out_dir / name)


def main():
    check(CAPTION)
    here = Path(__file__).resolve().parent
    encoded = (here / DATA_NAME).read_bytes()
    image = base64.b64decode(encoded)
    out = destination()
    emit(out, "entry.png", image)
    emit(out, "entry.txt", (CAPTION + "\n").encode("utf-8"))
    print(CAPTION)
    print(f"[{len(CAPTION)}/{MAX_CAPTION} chars, {len(image)} image bytes -> {out}]",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
