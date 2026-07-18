<p align="center">
  <img src="bannergithubindictoken.png" alt="IndicToken Banner" width="100%">
</p>

<h1 align="center">IndicToken</h1>

<p align="center">
  <strong>A multilingual tokenizer for 22+ Indian languages</strong>
</p>

<p align="center">
  <a href="https://github.com/ailaysa/indictoken/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-Apache%202.0-blue.svg" alt="License">
  </a>
 
  <a href="https://github.com/ailaysa/indictoken/pulls">
    <img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome">
  </a>
  <a href="https://github.com/ailaysa/indictoken/issues">
    <img src="https://img.shields.io/github/issues/ailaysa/indictoken" alt="Issues">
  </a>
</p>

---

**IndicToken** is an open-source, multilingual tokenizer built specifically for the linguistic diversity of the Indian subcontinent. It handles **22+ Scheduled Languages** of India with language-aware normalization, segmentation, and subword tokenization — filling a critical gap in NLP tooling for Indic languages.

> **Currently in Phase 1: Dataset Collection & Curation**
> We are building the foundation. Join us to collect, clean, and curate training data across all Indic languages.

---

## Why IndicToken?

| Problem | IndicToken Solution |
|---|---|
| Most tokenizers are English-centric | Purpose-built for Indic script morphology |
| No unified tokenizer for Indian languages | Single library for 22+ languages |
| Poor handling of Devanagari, Bengali, Tamil, etc. | Script-aware normalization and segmentation |
| Community efforts are fragmented | Centralized, community-driven project |

---

## Supported Languages

<details>
<summary><strong>Click to expand — 22+ Scheduled Languages</strong></summary>

| # | Language | Code | Script |
|---|---|---|---|
| 1 | Assamese | `as` | Eastern Nagari |
| 2 | Bengali | `bn` | Eastern Nagari |
| 3 | Bodo | `brx` | Devanagari |
| 4 | Dogri | `doi` | Devanagari |
| 5 | English | `en` | Latin |
| 6 | Gujarati | `gu` | Gujarati |
| 7 | Hindi | `hi` | Devanagari |
| 8 | Kannada | `kn` | Kannada |
| 9 | Kashmiri | `ks` | Perso-Arabic / Devanagari |
| 10 | Konkani | `gom` | Devanagari |
| 11 | Maithili | `mai` | Devanagari |
| 12 | Malayalam | `ml` | Malayalam |
| 13 | Manipuri (Meitei) | `mni` | Meitei Mayek / Bengali |
| 14 | Marathi | `mr` | Devanagari |
| 15 | Nepali | `ne` | Devanagari |
| 16 | Odia | `or` | Odia |
| 17 | Punjabi | `pa` | Gurmukhi |
| 18 | Sanskrit | `sa` | Devanagari |
| 19 | Santali | `sat` | Ol Chiki |
| 20 | Sindhi | `sd` | Perso-Arabic / Devanagari |
| 21 | Tamil | `ta` | Tamil |
| 22 | Telugu | `te` | Telugu |
| 23 | Urdu | `ur` | Perso-Arabic |

</details>

---

## Quick Start

> **The core modules are stubs — they define the API but await implementation.
> This is intentional: the project is community-driven, and every module is open for contribution.**

```bash
git clone https://github.com/ailaysa/indictoken.git
cd indictoken
pip install -e ".[dev]"
```

```python
from indictoken.tokenizer import IndicTokenizer

tokenizer = IndicTokenizer()

# Once implemented by contributors:
result = tokenizer.tokenize("नमस्ते, आप कैसे हैं?", language="hi")
print(result.tokens)
# ['नमस्ते', ',', 'आप', 'कैसे', 'हैं', '?']
```

**Want to make this work?** Pick a stub from the [Roadmap](ROADMAP.md) and implement it!

---

## Architecture

```
Input Text
    │
    ▼
┌──────────────────┐     ┌──────────────────────┐
│  Language Detect  │ ──→ │ language.py  [STUB]  │
└────────┬─────────┘     └──────────────────────┘
         │
         ▼
┌──────────────────┐     ┌──────────────────────┐
│    Normalize      │ ──→ │ normalize.py [STUB]  │
└────────┬─────────┘     └──────────────────────┘
         │
         ▼
┌──────────────────┐     ┌──────────────────────┐
│     Segment      │ ──→ │ sentence.py  [STUB]  │
└────────┬─────────┘     └──────────────────────┘
         │
         ▼
┌──────────────────┐     ┌──────────────────────┐
│    Tokenize      │ ──→ │ tokenizer.py [STUB]  │
└────────┬─────────┘     └──────────────────────┘
         │
         ▼
    Token Output
```

> Every `[STUB]` module has a class skeleton with docstrings describing what to implement.
> Contributors pick a module, implement it, and submit a PR.

---

## Project Phases

| Phase | Focus | Status | What's Needed |
|---|---|---|---|
| **Phase 1** | Dataset collection & curation | 🟡 In Progress | Data scripts, cleaning, metadata |
| **Phase 2** | Text normalization | 🟡 Stub ready | Implement `normalize.py` |
| **Phase 3** | Sentence & word segmentation | 🟡 Stub ready | Implement `sentence.py` |
| **Phase 4** | Language detection | 🟡 Stub ready | Implement `language.py` |
| **Phase 5** | Core tokenizer | 🟡 Stub ready | Implement `tokenizer.py` (after 2-4) |
| **Phase 6** | Subword tokenizer training | 🔴 Blocked | Needs Phase 1 + 5 |
| **Phase 7** | Evaluation & benchmarks | 🔴 Blocked | Needs Phase 6 |
| **Phase 8** | Packaging & release | 🔴 Blocked | Needs Phase 7 |

---

## Contributing

We welcome contributions from everyone — developers, linguists, researchers, and enthusiasts.

**[Read the Contributing Guide →](CONTRIBUTING.md)**

**[View the Roadmap →](ROADMAP.md)**

**[Join the Discussion →](https://github.com/ailaysa/indictoken/discussions)**

---

## Repository Structure

```
IndicToken/
├── indictoken/           # Core Python package
│   ├── tokenizer.py      # Main tokenizer interface
│   ├── normalize.py      # Text normalization (Unicode, Indic-specific)
│   ├── language.py       # Language detection & metadata
│   ├── sentence.py       # Sentence segmentation
│   ├── utils.py          # Shared utilities
│   └── __init__.py       # Public API
├── datasets/             # Collected & curated datasets
├── benchmarks/           # Evaluation scripts & results
├── examples/             # Usage examples
├── scripts/              # Data collection & processing scripts
├── tests/                # Test suite
├── docs/                 # Documentation
└── .github/              # CI/CD, issue templates, governance
```

---

## License

This project is licensed under the **Apache License 2.0** — see the [LICENSE](LICENSE) file.

---

## Citation

If you use IndicToken in your research, please cite:

```bibtex
@software{indictoken2026,
  title       = {IndicToken: A Multilingual Tokenizer for Indian Languages},
  author      = {IndicToken Contributors},
  year        = {2026},
  url         = {https://github.com/ailaysa/indictoken},
  license     = {Apache-2.0}
}
```

---

<p align="center">
  Built with ❤️ by the <a href="https://github.com/Ailaysa-Technologies">Ailaysa</a> community
</p>
