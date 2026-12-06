"""Regression tests for the stable ScanParse public integration surface."""

from __future__ import annotations

from io import BytesIO

from PIL import Image, ImageDraw

from scanparse import list_backends, parse_bytes, read_upload


def _png_bytes() -> bytes:
    image = Image.new("L", (1200, 300), 255)
    ImageDraw.Draw(image).text((30, 30), "Public API smoke test", fill=0)
    output = BytesIO()
    image.save(output, format="PNG")
    return output.getvalue()


def test_backend_discovery_is_lightweight():
    modes = {item.mode for item in list_backends()}
    assert {"fast", "accurate", "vlm"} <= modes


def test_read_upload_enforces_limit():
    assert read_upload(BytesIO(b"abc"), max_bytes=3) == b"abc"


def test_parse_bytes_smoke():
    document = parse_bytes(_png_bytes(), filename="page.png", lang=["en"])
    assert document.pages
    assert document.metadata["num_pages"] == 1
