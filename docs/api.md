# API reference

## `parse(source, ...)`

`parse()` accepts an image or PDF path and returns a `Document`. The main arguments are `lang`, `mode`, `allowed_root`, `retry_on_low_confidence`, and preprocessing options such as `dpi`, `deskew_on`, `denoise_strength`, `contrast`, `binarize_on`, and `upsample`.

The supported modes are `fast` for Tesseract, `accurate` for optional Surya, and `vlm` for optional PaddleOCR. The base install supports only the fast mode unless the host has installed the relevant optional dependency.

## `parse_bytes(data, ...)`

`parse_bytes()` accepts bytes-like upload content and a display filename. It validates the byte signature, writes to a private temporary file, invokes `parse()`, and removes the temporary file by default. Use this helper in web upload handlers instead of constructing paths from client-provided names.

## `Document`

A document contains pages and typed blocks. Each block may include text, language, confidence, and a normalized bounding box. `to_dict()` returns JSON-compatible data. `to_markdown(path=None)` and `to_json(path=None)` return strings and optionally write files. `to_docx(path)` requires the `docx` extra.

## Backend discovery

`list_backends()` returns metadata without downloading or initializing models. This supports UI selectors and health checks without making the lightweight import path heavy.

## HTTP API

Install `scanparse[api]`, run `scanparse-api`, and send `multipart/form-data` to `POST /v1/parse`. The endpoint accepts `file`, `lang`, and `mode` and returns the document dictionary. `GET /healthz` returns a small health response. The included service is a reference integration, not an authentication layer; secure it before exposure beyond a trusted local process.
