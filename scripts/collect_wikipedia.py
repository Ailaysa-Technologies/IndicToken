"""Collect Wikipedia dumps for Indic languages.

Downloads and preprocesses Wikipedia article dumps from Wikimedia.
Currently supports plain-text extraction from JSON dumps.

Usage:
    python scripts/collect_wikipedia.py --language hi --output datasets/hindi/
    python scripts/collect_wikipedia.py --language all --output datasets/
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List


# Mapping of Indic language codes to Wikipedia project names
WIKIPEDIA_LANGUAGES = {
    "as": "aswiki",
    "bn": "bnwiki",
    "gu": "guwiki",
    "hi": "hiwiki",
    "kn": "knwiki",
    "ml": "mlwiki",
    "mr": "mrwiki",
    "ne": "nepaliwiki",
    "or": "oriwiki",
    "pa": "pawiki",
    "sa": "sawiki",
    "ta": "tawiki",
    "te": "tewiki",
    "ur": "urwiki",
}


def get_dump_url(lang_code: str) -> str:
    """Return the download URL for a language's latest articles dump."""
    wiki_name = WIKIPEDIA_LANGUAGES.get(lang_code)
    if not wiki_name:
        raise ValueError(f"Language '{lang_code}' not mapped to a Wikipedia project")
    return (
        f"https://dumps.wikimedia.org/{wiki_name}/latest/"
        f"{wiki_name}-latest-pages-articles.json.bz2"
    )


def extract_articles(dump_path: str) -> List[str]:
    """Extract plain text articles from a Wikipedia JSON dump.

    Yields one string per article (title + body).
    """
    import bz2

    articles: List[str] = []
    with bz2.open(dump_path, "rt", encoding="utf-8") as f:
        for line in f:
            try:
                page = json.loads(line)
                if page.get("type") == "article":
                    title = page.get("title", "")
                    body = page.get("text", "")
                    if body.strip():
                        articles.append(f"{title}\n{body}")
            except json.JSONDecodeError:
                continue
    return articles


def write_output(articles: List[str], output_dir: str, lang_code: str) -> None:
    """Write extracted articles to a text file."""
    out_path = Path(output_dir) / f"{lang_code}.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        for article in articles:
            # Split into sentences (simple danda + period heuristic)
            for sentence in article.split("।"):
                sentence = sentence.strip()
                if sentence:
                    f.write(sentence + "।\n")
    print(f"  Wrote {len(articles)} articles to {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Collect Wikipedia dumps for Indic languages")
    parser.add_argument(
        "--language", required=True,
        help="ISO 639 code (e.g., 'hi') or 'all' for all mapped languages",
    )
    parser.add_argument(
        "--output", required=True,
        help="Output directory",
    )
    args = parser.parse_args()

    if args.language == "all":
        languages = list(WIKIPEDIA_LANGUAGES.keys())
    else:
        languages = [args.language]

    for lang in languages:
        if lang not in WIKIPEDIA_LANGUAGES:
            print(f"  Skipping '{lang}' — not in Wikipedia mapping", file=sys.stderr)
            continue
        url = get_dump_url(lang)
        print(f"[{lang}] Dump URL: {url}")
        print(f"  Download and extraction not yet automated.")
        print(f"  Please download manually and place in {args.output}/")
        print(f"  Then run: python scripts/collect_wikipedia.py --language {lang} --output {args.output}")


if __name__ == "__main__":
    main()
