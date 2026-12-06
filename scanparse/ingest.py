"""Safe ingestion helpers for bytes and file-like upload objects."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import BinaryIO

from scanparse.parsers import parse
from scanparse.security import MAX_FILE_BYTES, sanitize_filename, validate_format


def parse_bytes(
    data: bytes,
    *,
    filename: str = "upload.bin",
    keep_temp: bool = False,
    **parse_kwargs,
):
    """Parse an uploaded document from memory using a private temporary file."""
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError("data must be bytes-like")
    raw = bytes(data)
    if len(raw) > MAX_FILE_BYTES:
        raise ValueError(f"upload exceeds the {MAX_FILE_BYTES} byte limit")
    validate_format(raw)
    suffix = Path(sanitize_filename(filename)).suffix.lower() or ".bin"
    fd, temp_name = tempfile.mkstemp(prefix="scanparse-", suffix=suffix)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(raw)
        return parse(temp_name, **parse_kwargs)
    finally:
        if not keep_temp:
            try:
                os.unlink(temp_name)
            except FileNotFoundError:
                pass


def read_upload(upload: BinaryIO, *, max_bytes: int = MAX_FILE_BYTES) -> bytes:
    """Read a file-like upload with a hard byte limit."""
    chunks: list[bytes] = []
    total = 0
    while True:
        chunk = upload.read(min(1024 * 1024, max_bytes - total + 1))
        if not chunk:
            break
        total += len(chunk)
        if total > max_bytes:
            raise ValueError(f"upload exceeds the {max_bytes} byte limit")
        chunks.append(chunk)
    return b"".join(chunks)
