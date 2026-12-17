"""Write the alarm clock / cat image to <output>/entry.png.

The asset is a 1024x1024 JPEG (275,093 bytes); the bounty gate accepts
PNG or JPEG bytes. Stdlib only; asset resolved relative to this file.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "alarm.jpg")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Fail loudly rather than hand the gate a truncated or oversized asset:
# the gate wants a whole JPEG/PNG of at most 1 MiB.
with open(ASSET, "rb") as fh:
    head = fh.read(3)
    fh.seek(-2, os.SEEK_END)
    tail = fh.read(2)
size = os.path.getsize(ASSET)
if head != b"\xff\xd8\xff" or tail != b"\xff\xd9" or size > 1_048_576:
    raise SystemExit(f"alarm.jpg failed gate pre-check: {size} bytes")

os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(ASSET, os.path.join(out_dir, "entry.png"))
