# Changelog

## 0.2.0 - unreleased

### Added

- Stable backend metadata registry with `list_backends()`.
- `parse_bytes()` and `read_upload()` helpers for safe application integrations.
- Optional FastAPI application at `scanparse.api:create_app`.
- `python -m scanparse` entry point.
- `scanparse --list-backends` command.
- Configuration dataclasses for resource limits and parse options.
- Public security guide and responsible disclosure policy.

### Security

- Check PDF page count before rasterization.
- Validate decoded image dimensions before OCR.
- Avoid unnecessary low-confidence retries when OCR confidence is adequate.
- Keep heavy backend imports lazy and the base installation local-first.

### Compatibility

The existing `parse()`, `preprocess()`, CLI formats, and Document exporters remain compatible with the 0.1 API.
