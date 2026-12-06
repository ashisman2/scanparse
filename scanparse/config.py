"""Configuration objects for ScanParse resource and quality controls."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ResourceLimits:
    """Hard limits applied before and during document processing."""

    max_file_bytes: int = 100 * 1024 * 1024
    max_image_dimension: int = 10_000
    max_pdf_pages: int = 500
    max_output_chars: int = 10_000_000


@dataclass(frozen=True)
class ParseOptions:
    """Explicit options shared by library, CLI, and web integrations."""

    languages: tuple[str, ...] = ("en", "hi")
    mode: str = "fast"
    dpi: float = 96.0
    retry_on_low_confidence: bool = True
    deskew_on: bool = True
    denoise_strength: int = 2
    contrast: bool = True
    binarize_on: bool = False
    upsample: bool = True
    flatten: bool = True
    max_upscale_factor: float = 3.0
