"""Minimal local ScanParse example.

Run with: python examples/basic.py path/to/scan.pdf
"""

from __future__ import annotations

import argparse
from pathlib import Path

from scanparse import parse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--mode", choices=["fast", "accurate", "vlm"], default="fast")
    parser.add_argument("--out", type=Path, default=Path("outputs"))
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    document = parse(str(args.source), lang=["en", "hi"], mode=args.mode)
    stem = args.source.stem
    document.to_markdown(str(args.out / f"{stem}.md"))
    document.to_json(str(args.out / f"{stem}.json"))
    print(f"Parsed {len(document.pages)} page(s) into {args.out}")


if __name__ == "__main__":
    main()
