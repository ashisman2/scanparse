# Architecture

ScanParse is organized as a small core with optional integrations. The base package performs local image repair, Tesseract OCR, document modeling, and exports. Heavy engines and web frameworks are imported only when explicitly selected.

## Repository layout

```text
scanparse/
├── scanparse/
│   ├── __init__.py        # stable public API and version
│   ├── __main__.py        # python -m scanparse
│   ├── api.py             # optional FastAPI application
│   ├── app.py             # optional Gradio UI
│   ├── backends/          # lightweight backend metadata/protocols
│   ├── cli.py             # scanparse command
│   ├── config.py          # typed options and resource limits
│   ├── document.py        # pages, blocks, exporters
│   ├── ingest.py          # safe bytes/file-like upload helpers
│   ├── lang.py            # English/Hindi script classification
│   ├── parsers.py         # orchestration and lazy OCR imports
│   ├── preprocessing.py   # image repair pipeline
│   └── security.py        # input validation and path controls
├── tests/                 # unit, integration, and benchmark tests
├── examples/              # library and API client examples
├── docs/                  # architecture, security, contribution docs
├── Dockerfile
└── pyproject.toml
```

## Processing flow

The parser validates the source before decoding it. PDFs are checked for page count before rasterization, and decoded images are checked for dimensions before preprocessing. Preprocessing enlarges, denoises, flattens illumination, normalizes contrast, deskews, and optionally binarizes the page.

The selected backend then recognizes the repaired page. The fast path lazily imports `pytesseract`; Surya and PaddleOCR are optional and only load when their modes are explicitly requested. Low-confidence fast-mode pages may be reprocessed with stronger denoising. Results are normalized into typed blocks with language, confidence, and relative bounding boxes.

The `Document` object is deliberately plain data. Exporters produce Markdown, JSON, or DOCX; downstream applications must treat all three as untrusted content if they will be rendered or processed further.

## Extension model

A new OCR engine should be implemented as a lazy adapter that accepts a preprocessed PIL image and returns `Block` objects. Add its installation instructions to `pyproject.toml`, metadata to `scanparse.backends`, and a benchmark mode to the test harness. Do not import large model libraries from `scanparse/__init__.py`.

## Service integration

Applications can use `parse()` for filesystem workflows or `parse_bytes()` for upload handlers. The optional FastAPI app is intentionally small and stateless; production applications should add authentication, request quotas, retention, and process isolation appropriate to their environment.
