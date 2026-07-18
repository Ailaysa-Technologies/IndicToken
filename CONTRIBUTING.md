# Contributing to IndicToken

Thank you for your interest in contributing to IndicToken! This project thrives on community participation, and every contribution matters.

## How to Contribute

### 1. Find an Issue

- Browse [open issues](https://github.com/Ailaysa-Technologies/IndicToken/issues) for tasks labeled `good first issue`, `help wanted`, or `phase-1`.
- If you have a new idea, [open an issue](https://github.com/Ailaysa-Technologies/IndicToken/issues/new) to discuss it first.

### 2. Fork & Branch

```bash
git clone https://github.com/<your-username>/indictoken.git
cd indictoken
git checkout -b feature/your-feature-name
```

### 3. Set Up Development Environment

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
pip install -e ".[dev]"
```

### 4. Make Your Changes

- Follow the existing code style (see below).
- Add tests for new functionality.
- Update documentation if needed.

### 5. Submit a Pull Request

- Write a clear PR title and description.
- Reference any related issues (`Closes #42`).
- Ensure all checks pass.

---

## Contribution Types

We welcome all forms of contribution:

| Type | Description |
|---|---|
| **Code** | Tokenizer logic, normalization, tests |
| **Data** | Dataset collection, cleaning, curation scripts |
| **Documentation** | Guides, API docs, examples |
| **Design** | Visual assets, UI for playground tools |
| **Linguistics** | Language-specific rules, validation |
| **Community** | Issue triage, code review, mentoring |

---

## Development Workflow

### Running Tests

```bash
pytest
```

### Linting & Formatting

```bash
ruff check indictoken/
ruff format indictoken/
```

### Type Checking

```bash
mypy indictoken/
```

---

## Code Style

- **Formatter/Linter**: Ruff (replaces flake8, isort, black)
- **Type hints**: Required for all public functions
- **Docstrings**: Google style
- **Max line length**: 100 characters

```python
def tokenize(self, text: str, *, language: str | None = None) -> TokenizationResult:
    """Tokenize text into words.

    Args:
        text: Input text in any supported Indic language.
        language: ISO 639 language code override.

    Returns:
        A TokenizationResult containing the tokens.
    """
```

---

## Dataset Contributions

Phase 1 focuses on dataset collection. Here's how to help:

1. **Find open-source Indic text** (Wikipedia, news sites, books with compatible licenses).
2. **Add metadata** about the source, language, and license in `datasets/metadata.jsonl`.
3. **Write a cleaning script** in `scripts/` following existing patterns.
4. **Validate** that the text is correctly encoded and language-appropriate.

See [`datasets/README.md`](datasets/README.md) for details.

---

## Reporting Bugs

When filing a bug report, please include:

1. Python version and OS
2. `pip show indictoken` output
3. Minimal code to reproduce
4. Expected vs actual output

---

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold its standards.

---

## Questions?

- Open a [Discussion](https://github.com/ailaysa/indictoken/discussions)
- Reach out on [GitHub Issues](https://github.com/ailaysa/indictoken/issues)

Thank you for making IndicToken better!
