# ScanParse

[![CI](https://github.com/ashisman2/scanparse/actions/workflows/ci.yml/badge.svg)](https://github.com/ashisman2/scanparse/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**ScanParse is a local-first Python toolkit for turning poor-quality English and Hindi (Devanagari) scans into structured Markdown, JSON, and DOCX.**

It combines document repair, OCR, confidence-aware retry, language tagging, safe input validation, and several developer interfaces. It runs locally by default; cloud OCR is not required.

## What it provides

- Quality-first preprocessing for faded, noisy, shadowed, skewed, and low-resolution scans.
- English + Hindi mixed-language support with per-block script classification.
- `fast` CPU mode using Tesseract LSTM.
- Optional `accurate` mode using Surya for difficult pages.
- Optional experimental `vlm` mode using PaddleOCR.
- Markdown, JSON, and DOCX export.
- Python API, CLI, optional FastAPI service, and Gradio UI.
- Magic-byte checks, file-size limits, decoded-dimension limits, PDF page limits, path confinement, and non-root container support.
- Reproducible CER/WER benchmarking rather than unsupported accuracy promises.

## Install

### Lightweight local installation

```bash
sudo apt-get install -y tesseract-ocr tesseract-ocr-eng tesseract-ocr-hin poppler-utils
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install scanparse
```

### From this repository

```bash
git clone https://github.com/ashisman2/scanparse.git
cd scanparse
python -m venv .venv
. .venv/bin/activate
pip install -e ".[dev,docx]"
```

Optional integrations:

```bash
pip install "scanparse[surya]"   # heavier accurate backend
pip install "scanparse[vlm]"     # experimental PaddleOCR backend
pip install "scanparse[ui]"       # Gradio browser UI
pip install "scanparse[api]"      # FastAPI service
pip install "scanparse[all]"      # all supported integrations
```

## Python API

```python
from scanparse import parse

doc = parse("document.pdf", lang=["en", "hi"], mode="fast")
doc.to_markdown("document.md")
doc.to_json("document.json")

from scanparse import parse_bytes

doc = parse_bytes(upload_bytes, filename="scan.pdf", lang=["en", "hi"])
print(doc.text)
```

Use `mode="accurate"` for the optional Surya backend on severely degraded pages. Inspect available modes without loading heavy models:

```python
from scanparse import list_backends
for backend in list_backends():
    print(backend.mode, backend.name, backend.optional_dependency)
```

## CLI

```bash
scanparse document.pdf --lang en,hi --mode fast --format all --out ./result
scanparse page.png --lang hi --mode accurate --format md --out ./result
scanparse --list-backends
python -m scanparse document.pdf --out ./result
```

Use `--allowed-root` when an application must restrict input reads to a known directory. OCR output is always treated as data, never as executable instructions.

## Optional API

Install the API extra and run:

```bash
pip install "scanparse[api]"
scanparse-api
```

The default server listens on `127.0.0.1:8000`. For production, place it behind an authenticated reverse proxy, use a job queue for expensive workloads, and enforce your own access-control and retention policies.

```bash
curl -F "file=@document.pdf" \
  "http://127.0.0.1:8000/v1/parse?lang=en,hi&mode=fast"
```

## Browser UI

```bash
pip install "scanparse[ui]"
scanparse --ui
```

The Gradio UI is intended for trusted local use. Do not expose it directly to the public internet without authentication, TLS, quotas, and a documented file-retention policy.

## Architecture

```text
input bytes/path
    ↓ security: size, magic bytes, path, page and dimension checks
preprocessing: upscale → denoise → illumination repair → contrast → deskew
    ↓
OCR backend: Tesseract fast | Surya accurate | PaddleOCR experimental
    ↓ confidence-aware retry and script classification
Document model: pages, typed blocks, confidence, bounding boxes
    ↓
Markdown | JSON | DOCX | Python/API responses
```

Heavy models are imported lazily so the default installation remains small and fast.

## Security model

ScanParse is designed to process untrusted uploads, but no package can guarantee safety against every malformed file or deployment mistake. Current controls include:

- Magic-byte format validation instead of trusting extensions.
- Compressed file-size, decoded image-dimension, and PDF page-count limits.
- Optional path confinement with `allowed_root`.
- Sanitized temporary filenames and automatic cleanup in `parse_bytes`.
- OCR output treated as data, never as executable instructions.
- Non-root Docker execution.
- Dependency and static security checks in CI.

See [`docs/security.md`](docs/security.md) and [`SECURITY.md`](SECURITY.md).

## Accuracy and performance

The repository includes a benchmark harness for character error rate (CER), word error rate (WER), and processing time. Existing synthetic results are indicative only and must not be treated as a guarantee for real archives. Always benchmark representative English and Hindi documents from your own collection.

```bash
python -m tests.benchmark.run_benchmark --mode fast --regenerate
```

Accuracy depends on scan quality, font, layout, language mix, DPI, and OCR model version. Handwriting and complex tables remain separate quality problems.

## Docker

```bash
docker build -t scanparse:local .
docker run --rm -p 7860:7860 scanparse:local
```

The image runs as a non-root user. Pin image and dependency versions before production use.

## Development

```bash
pip install -e ".[dev,docx]"
pytest -q
ruff check scanparse tests
python -m build
```

Contributions should include tests and, for OCR changes, benchmark evidence. See [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md) and [`docs/architecture.md`](docs/architecture.md).

## License

ScanParse is released under the MIT License. See [`LICENSE`](LICENSE).
