"""Backend contracts used by ScanParse integrations."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol, Sequence


@dataclass(frozen=True)
class BackendInfo:
    """Human-readable metadata for an OCR backend."""

    name: str
    mode: str
    description: str
    languages: tuple[str, ...]
    optional_dependency: str | None = None


class OCRBackend(Protocol):
    """Protocol implemented by OCR engines used by an adapter."""

    info: BackendInfo

    def recognize(self, image: Any, languages: Sequence[str]):
        """Recognize one preprocessed image and return ScanParse blocks."""
