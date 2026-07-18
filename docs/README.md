# IndicToken Documentation

This directory contains the full documentation for IndicToken.

## Structure

```
docs/
├── getting-started.md    # Installation and quick start
├── languages.md          # Supported languages details
├── normalization.md      # Text normalization pipeline
├── tokenization.md       # Tokenization API reference
├── datasets.md           # Dataset format and contribution guide
├── benchmarks.md         # Evaluation results and methodology
└── api/                  # Auto-generated API docs
```

## Building Locally

```bash
pip install -e ".[docs]"
mkdocs serve
```

Then open http://127.0.0.1:8000 in your browser.
