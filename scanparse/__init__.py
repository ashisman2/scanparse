"""ScanParse: Open-source parser for poor-quality English & Hindi scanned documents.

ScanParse is designed to turn degraded, low-quality scans (books, forms, archives)
into clean, structured, developer-friendly output (Markdown, JSON, DOCX).

Typical usage::

    from scanparse import parse

    doc = parse("scan.png", lang=["en", "hi"], mode="accurate")
    print(doc.to_markdown())
    doc.to_docx("output.docx")
"""

from scanparse.backends import BackendInfo, list_backends
from scanparse.config import ParseOptions, ResourceLimits
from scanparse.document import Block, BlockType, Document
from scanparse.ingest import parse_bytes, read_upload
from scanparse.parsers import parse
from scanparse.preprocessing import preprocess

__version__ = "0.2.0"

__all__ = [
    "parse",
    "parse_bytes",
    "read_upload",
    "preprocess",
    "Document",
    "Block",
    "BlockType",
    "BackendInfo",
    "list_backends",
    "ParseOptions",
    "ResourceLimits",
]
