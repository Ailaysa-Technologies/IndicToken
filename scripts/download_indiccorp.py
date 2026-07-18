"""Download and prepare IndicCorp / AI4Bharat parallel data.

IndicCorp v2: https://ai4bharat.iitm.ac.in/corpora/indiccorp-v2
Samanantar:   https://github.com/AI4Bharat/samanantar

Usage:
    python scripts/download_indiccorp.py --language hi --output datasets/hindi/
"""

import argparse
import sys
from pathlib import Path


INDICCORP_LANGUAGES = [
    "as", "bn", "gu", "hi", "kn", "ml", "mr", "or", "pa", "ta", "te", "ur",
]


def download_indiccorp(lang_code: str, output_dir: str) -> None:
    """Placeholder for IndicCorp download logic."""
    print(f"  IndicCorp download for '{lang_code}'")
    print(f"  URL: https://ai4bharat.iitm.ac.in/corpora/indiccorp-v2")
    print(f"  Output: {output_dir}")
    print(f"  Status: Manual download required — automate this script.")


def main():
    parser = argparse.ArgumentParser(description="Download IndicCorp parallel data")
    parser.add_argument("--language", required=True, help="Language code or 'all'")
    parser.add_argument("--output", required=True, help="Output directory")
    args = parser.parse_args()

    if args.language == "all":
        langs = INDICCORP_LANGUAGES
    else:
        langs = [args.language]

    for lang in langs:
        download_indiccorp(lang, args.output)


if __name__ == "__main__":
    main()
