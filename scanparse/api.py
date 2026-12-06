"""Optional HTTP API for ScanParse integrations.

Install with ``pip install 'scanparse[api]'`` and run with:
``uvicorn scanparse.api:app --host 127.0.0.1 --port 8000``.
"""

from __future__ import annotations

from typing import Annotated

try:
    import multipart  # noqa: F401 - provided by the api extra
    from fastapi import FastAPI, File, HTTPException, UploadFile
except ImportError:  # pragma: no cover - exercised when the extra is absent
    FastAPI = None  # type: ignore[assignment]

from scanparse.ingest import parse_bytes


def create_app():
    """Create the optional FastAPI app, failing clearly if not installed."""
    if FastAPI is None:
        raise RuntimeError("Install the API extra first: pip install 'scanparse[api]'")

    application = FastAPI(
        title="ScanParse API",
        version="0.2.0",
        description="Local-first English and Hindi scanned-document parsing API.",
    )

    @application.get("/healthz")
    def healthz() -> dict[str, str]:
        return {"status": "ok", "service": "scanparse"}

    @application.post("/v1/parse")
    async def parse_upload(
        file: Annotated[UploadFile, File(description="PNG, JPEG, WebP, TIFF, or PDF")],
        lang: str = "en,hi",
        mode: str = "fast",
    ) -> dict:
        raw = await file.read()
        try:
            doc = parse_bytes(
                raw,
                filename=file.filename or "upload.bin",
                lang=[item.strip() for item in lang.split(",") if item.strip()],
                mode=mode,
            )
            return doc.to_dict()
        except Exception as exc:  # translate parser errors; do not leak paths
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    return application


if FastAPI is not None:
    app = create_app()
else:  # pragma: no cover
    app = None


def main() -> None:
    """Launch the optional API with Uvicorn."""
    if FastAPI is None:
        raise RuntimeError("Install the API extra first: pip install 'scanparse[api]'")
    import uvicorn

    uvicorn.run("scanparse.api:app", host="127.0.0.1", port=8000, reload=False)
