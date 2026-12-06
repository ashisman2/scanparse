# Security guide

ScanParse is a local-first parser that may receive untrusted images and PDFs. The library validates input and limits common resource-exhaustion paths, but the host application remains responsible for authentication, authorization, quotas, isolation, and data retention.

## Safe integration defaults

- Prefer `parse_bytes()` for web uploads so filenames are sanitized and temporary files are removed automatically.
- Use `allowed_root` when accepting filesystem paths from another component.
- Keep the worker non-root and use a dedicated working directory.
- Set CPU, memory, wall-clock, output-size, and concurrency limits around the parser.
- Keep OCR output as untrusted data. Do not execute Markdown, JSON fields, or DOCX content.
- Pin dependencies and review optional OCR model downloads before installation.

## Input controls

ScanParse checks magic bytes, file size, decoded image dimensions, and PDF page count. These controls should be complemented by:

- Reverse-proxy request limits.
- Per-user rate and concurrency limits.
- A temporary-directory quota.
- Timeouts around PDF rendering and OCR.
- Cleanup on both success and failure.
- Antivirus or content-disarm tooling where required by the organization.

## AI and agent integrations

OCR text can contain instructions intended to influence a downstream language model. Treat every OCR block as untrusted external content. Delimit it in prompts, do not place it in system instructions, and require schema validation and human approval before any external action.

## Reporting

Do not publish exploit details in a public issue. Report suspected vulnerabilities privately to the repository maintainers and include the affected version, reproduction steps, impact, and a minimal safe sample.
