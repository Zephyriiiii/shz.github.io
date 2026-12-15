#!/usr/bin/env python3
"""Update the Shields.io endpoint for all OpenFrogNano-4B model downloads."""

import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

SEARCH_TERM = "OpenFrogNano-4B"
API_URL = "https://huggingface.co/api/models?" + urlencode(
    {"search": SEARCH_TERM, "limit": 100}
)
OUTPUT_PATH = Path(__file__).resolve().parents[1] / "data" / "openfrognano-downloads.json"


def fetch_models() -> list[dict]:
    request = Request(API_URL, headers={"User-Agent": "shz.github.io OpenFrogNano badge"})
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if not isinstance(payload, list):
        raise RuntimeError("Hugging Face returned an unexpected response")
    return payload


def main() -> None:
    models = fetch_models()
    if not models:
        raise RuntimeError(f"Hugging Face returned no repositories for {SEARCH_TERM!r}")
    downloads = [int(model.get("downloads", 0)) for model in models]
    total = sum(downloads)
    endpoint = {
        "schemaVersion": 1,
        "label": "HF downloads",
        "message": f"{total:,}",
        "color": "blue",
        "namedLogo": "huggingface",
        "cacheSeconds": 300,
    }
    OUTPUT_PATH.write_text(json.dumps(endpoint, indent=2) + "\n", encoding="utf-8")
    print(f"Counted {len(models)} Hugging Face repositories, {total:,} downloads")


if __name__ == "__main__":
    main()
