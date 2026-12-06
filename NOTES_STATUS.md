# ScanParse Build Status Notes (internal)

## Key state
- Repo: https://github.com/ashisman2/scanparse — PRIVATE, do NOT push until user approves accuracy results.
- Working dir: /home/ubuntu/scanparse (git repo, all files untracked locally, no commits yet)
- User requirement: report confidence/accuracy % BEFORE pushing; repo stays private; approval required to push.

## Final accuracy benchmark results (fast mode, synthetic degraded set, regenerate)
- English: Avg CER ~1.6% (0.0-8.1% per page), ~2.9s/page CPU
- Hindi: Avg CER ~0.4% (0.0-1.9% per page), ~3.0s/page CPU
- All 18 unit tests pass; ruff lint needs final pass (fixing E501 long lines one by one)

## Benchmark caveat discovered earlier
- Synthetic set initially used a font missing Devanagari glyphs (tofu boxes) → inflated CER; fixed by using /usr/share/fonts/truetype/lohit-devanagari/Lohit-Devanagari.ttf in tests/benchmark/__init__.py
- Ubuntu's default hin.traineddata was legacy (1.1MB); tessdata_best LSTM model (11.9MB) copied to /usr/share/tesseract-ocr/5/tessdata/hin.traineddata → critical for Hindi accuracy. Dockerfile should download tessdata_best hin model too.

## Remaining to do
1. Finish fixing E501/F821 lint errors in: scanparse/document.py (line ~102 duplicate), scanparse/cli.py (line 74 print), scanparse/parsers.py (line 75 region OK now), tests/benchmark/__init__.py (line ~52), tests/benchmark/run_benchmark.py (line 79 f-string missing close paren), security.py (unused `struct` import F401)
2. Update Dockerfile to download tessdata_best hin.traineddata
3. Verify: ruff clean, pytest green, CLI smoke test (scanparse --out works)
4. Commit and show accuracy report to user, ask approval
5. On approval: commit + push (keep repo private), maybe add README benchmark table already written

## Files already complete
- scanparse/{__init__,security,lang,preprocessing,parsers,document,cli,app}.py
- tests/test_scanparse.py, tests/benchmark/{__init__,run_benchmark}.py
- pyproject.toml (MIT, lightweight default deps; extras: surya, vlm, ui, security, dev)
- .github/workflows/ci.yml (lint+test 3.10-3.12+pip-audit), Dockerfile, LICENSE, README.md, docs/{architecture,CONTRIBUTING}.md

## Architecture decisions
- fast mode = Tesseract LSTM (eng+hin), default; accurate = Surya (opt-in heavy); vlm = PaddleOCR (experimental)
- preprocess default = enhanced grayscale (binarize off by default) — LSTM reads grayscale better on degraded scans
- Auto-retry layer: low-confidence pages re-run with max denoise, keep better result
- Security: magic-byte sniff, 100MiB cap, 10000px cap, 500-page PDF cap, path validation, filename sanitization
- Preprocess order: upscale(<=3x) -> denoise -> flatten_illumination (morph background division) -> CLAHE -> deskew -> (binarize)
- Tesseract config: --psm 6 --oem 1 --dpi {effective=150..600 based on input dpi*3}
