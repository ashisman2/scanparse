#!/usr/bin/env python3
"""Diagnose Hindi OCR: try multiple traineddata sources and render sizes."""
import os
import subprocess
import sys

import pytesseract
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, "/home/ubuntu/scanparse")

GT = "यह इनवॉइस जारी तारीख से तीस दिन के अंदर भुगतान योग्य है।"

FONT = None
for p in ["/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
    if os.path.exists(p):
        FONT = p
        break

# Clean render with default font (Liberation) for comparison
def render(text, size=64):
    img = Image.new("L", (2400, 500), 255)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, size)
    d.text((40, 30), text, fill=0, font=f)
    return img

# 1) Which traineddata files does Tesseract see, and their version?
os.environ["TESSDATA_PREFIX"] = "/usr/share/tessdata/"
print(
    "system hin:",
    subprocess.run(
        ["tesseract", "--print-parameters", "1>/dev/null"],
        capture_output=True,
        text=True,
    ).stderr[:0],
)

for name, prefix in [("system-ubuntu", "/usr/share/tesseract-ocr/5/tessdata/"),
                     ("tessdata_best", os.path.expanduser("~/.tessdata/"))]:
    os.environ["TESSDATA_PREFIX"] = prefix
    for h in (render(GT, 48), render(GT, 64)):
        out = pytesseract.image_to_string(h, lang="hin", config="--psm 6 --dpi 300").strip()
        print(f"[{name}] size={h.size[1]//300*300+48}pt: {out[:100]!r}")
    # LSTM check: print traineddata file header
    td = os.path.join(prefix.rstrip("/"), "hin.traineddata")
    if os.path.exists(td):
        with open(td, "rb") as fh:
            hdr = fh.read(64)
        print(f"[{name}] hin.traineddata header:", hdr[:32], "size:", os.path.getsize(td))
