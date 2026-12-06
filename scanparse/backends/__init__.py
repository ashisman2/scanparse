"""OCR backend discovery without eagerly loading optional model dependencies."""

from __future__ import annotations

from scanparse.backends.base import BackendInfo, OCRBackend

BACKENDS: tuple[BackendInfo, ...] = (
    BackendInfo(
        name="Tesseract LSTM",
        mode="fast",
        description="CPU-first OCR for English and Hindi with minimal local dependencies.",
        languages=("en", "hi"),
        optional_dependency="tesseract-ocr + tesseract-ocr-hin",
    ),
    BackendInfo(
        name="Surya",
        mode="accurate",
        description="Optional layout-aware recognition for severely degraded pages.",
        languages=("en", "hi"),
        optional_dependency="scanparse[surya]",
    ),
    BackendInfo(
        name="PaddleOCR",
        mode="vlm",
        description="Optional experimental alternative backend.",
        languages=("en", "hi"),
        optional_dependency="scanparse[vlm]",
    ),
)


def list_backends() -> tuple[BackendInfo, ...]:
    """Return backend metadata without downloading models or starting engines."""
    return BACKENDS


__all__ = ["BackendInfo", "OCRBackend", "BACKENDS", "list_backends"]
