"""Example client for the optional ScanParse API.

Requires: pip install requests
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import requests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--url", default="http://127.0.0.1:8000/v1/parse")
    args = parser.parse_args()

    with args.source.open("rb") as handle:
        response = requests.post(
            args.url,
            params={"lang": "en,hi", "mode": "fast"},
            files={"file": (args.source.name, handle)},
            timeout=300,
        )
    response.raise_for_status()
    print(json.dumps(response.json(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
