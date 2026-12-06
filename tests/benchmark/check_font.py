#!/usr/bin/env python3
"""Check whether the benchmark font actually renders Devanagari glyphs."""
import sys

import numpy as np

sys.path.insert(0, "/home/ubuntu/scanparse")
from tests.benchmark import _available_font, render_text

# render a Hindi sample and inspect pixel darkness in glyph area
img = render_text("अ भ क स म", width=1400, height=600, font_size=42)
arr = np.array(img)
print("font used:", _available_font(42))
print("min pixel:", arr.min(), "frac dark:", (arr < 128).mean())
img.save("/tmp/font_test.png")
