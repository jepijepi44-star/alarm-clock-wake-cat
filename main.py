"""Write the alarm clock / cat image to <output>/entry.png.

The asset is a 1024x1024 JPEG (275,093 bytes); the bounty gate accepts
PNG or JPEG bytes. Stdlib only; asset resolved relative to this file.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "alarm.jpg")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(ASSET, os.path.join(out_dir, "entry.png"))
