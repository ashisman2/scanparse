#!/usr/bin/env python3
"""Deep-dive on sample_05: stages of preprocessing and per-stage OCR."""
import os
import sys

import cv2
import numpy as np
import pytesseract
from PIL import Image

sys.path.insert(0, "/home/ubuntu/scanparse")

D = "/home/ubuntu/scanparse/tests/benchmark/data"
img = Image.open(os.path.join(D, "sample_05_hi.png")).convert("L")
gt = open(os.path.join(D, "sample_05_hi.txt"), encoding="utf-8").read().strip()
print("GT:", gt)

stages = []
arr = np.array(img)
h, w = arr.shape

def ocr(im, dpi=96, label=""):
    out = pytesseract.image_to_string(im, lang="hin", config=f"--psm 6 --dpi {dpi}").strip()
    print(f"[{label}] {out[:90]!r}")
    return out

ocr(img, 96, "RAW 96")

# Stage 1: upscale only
a1 = cv2.resize(arr, (w * 3, h * 3), interpolation=cv2.INTER_LANCZOS4)
ocr(Image.fromarray(a1), 288, "UPSCALE3x")

# Stage 2: + denoise
a2 = cv2.fastNlMeansDenoising(a1, None, h=14, templateWindowSize=7, searchWindowSize=21)
ocr(Image.fromarray(a2), 288, "+DENOISE")

# Stage 3: + illumination flatten
bg = cv2.morphologyEx(a2, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (153, 153)))
bg = cv2.morphologyEx(bg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (153, 153)))
a3 = np.clip(
    np.where(bg > 0, a2.astype(np.float32) / bg.astype(np.float32) * 255, 0),
    0,
    255,
).astype(np.uint8)
ocr(Image.fromarray(a3), 288, "+FLATTEN")
Image.fromarray(a3).save("/tmp/stage_flatten.png")

# Stage 4: + CLAHE
clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
a4 = clahe.apply(a3)
ocr(Image.fromarray(a4), 288, "+CLAHE")

# Stage 5: + sauvola binarize
f = a4.astype(np.float32)
mean = cv2.boxFilter(f, -1, (25, 25))
sqmean = cv2.boxFilter(f * f, -1, (25, 25))
std = cv2.sqrt(np.maximum(sqmean - mean * mean, 0.0))
thresh = mean * (1 + 0.34 * (std / 128.0 - 1))
a5 = np.where(a4 > thresh, 255, 0).astype(np.uint8)
ocr(Image.fromarray(a5), 288, "+SAUVOLA")
Image.fromarray(a5).save("/tmp/stage_sauvola.png")

# Also try raw image with best model and no preprocessing, psm 3
ocr(img, 300, "RAW 300 (no prep)")
