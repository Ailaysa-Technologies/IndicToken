# IndicToken Roadmap

## Vision

Build the definitive open-source tokenizer for Indian languages — fast, accurate, and community-driven.

> **Status**: Project scaffolded. All core modules are **stubs waiting for implementation**.
> Every phase below is open for contribution. Pick a task, claim it, and build it.

---

## Phase 1: Dataset Collection & Curation (Current Focus)

**Goal**: Assemble clean, representative training data for 22+ Indic languages.

| Task | Status | Help Needed |
|---|---|---|
| Define dataset schema & standards | Done | — |
| Wikipedia dumps for all 22+ languages | Open | Download, clean, and add metadata |
| IndicCorp / OSCAR / FLORES subsets | Open | Download and prepare |
| Data cleaning pipeline (scripts/) | Open | Write cleaning scripts per language |
| Dataset statistics & quality reports | Open | Analyze collected data |
| Community data contribution guidelines | Done | — |

**How to help**: See [`datasets/README.md`](datasets/README.md) and pick an issue labeled `phase-1`.

---

## Phase 2: Text Normalization — `indictoken/normalize.py`

**Goal**: Robust, script-aware normalization for all Indic scripts.

| Task | Status | Contributor |
|---|---|---|
| Unicode NFC/NFKC normalization | **Stub** — needs implementation | — |
| Zero-width character stripping | **Stub** | — |
| Virama / halant standardization | **Stub** | — |
| Nukta diacritic handling | **Stub** | — |
| Indic digit → ASCII conversion | **Stub** | — |
| Punctuation standardization | **Stub** | — |
| Language-specific rules (per script) | **Stub** | — |
| Whitespace cleanup | **Stub** | — |

**Good first issue**: Pick any row and implement the corresponding method.

---

## Phase 3: Sentence & Word Segmentation — `indictoken/sentence.py`

**Goal**: Accurate boundary detection for Indic scripts.

| Task | Status | Contributor |
|---|---|---|
| Danda-aware sentence splitting | **Stub** | — |
| Abbreviation handling (श्री., डॉ.) | **Stub** | — |
| Word segmentation for agglutinative scripts | **Stub** | — |
| Mixed-script handling (Hinglish) | **Stub** | — |
| Character offset preservation | **Stub** | — |

---

## Phase 4: Language Detection — `indictoken/language.py`

**Goal**: Identify the dominant language from raw text.

| Task | Status | Contributor |
|---|---|---|
| Populate SUPPORTED_LANGUAGES (22+ entries) | **Stub** | — |
| Unicode script-range detection | **Stub** | — |
| Script → language mapping | **Stub** | — |
| Confidence scoring | **Stub** | — |
| Disambiguation for shared scripts | **Stub** | — |

---

## Phase 5: Core Tokenizer — `indictoken/tokenizer.py`

**Goal**: Unified tokenization API.

| Task | Status | Contributor |
|---|---|---|
| IndicTokenizer class with full pipeline | **Stub** | — |
| Word-level tokenization (whitespace + punct) | **Stub** | — |
| Conjunct cluster handling (virama-aware) | **Stub** | — |
| Batch tokenization | **Stub** | — |
| Sentence-level tokenization | **Stub** | — |
| TokenizationResult dataclass | **Done** | — |

**Depends on**: Phases 2, 3, 4 (normalizer, segmenter, detector).

---

## Phase 6: Subword Tokenizer Training

**Goal**: Train BPE / Unigram tokenizers from curated data.

| Task | Status |
|---|---|
| Vocabulary size selection per language | Pending |
| BPE trainer | Pending |
| Unigram trainer | Pending |
| Joint multi-language tokenizer | Pending |
| Per-language specialized tokenizers | Pending |

**Depends on**: Phase 1 (datasets) + Phase 5 (base tokenizer).

---

## Phase 7: Evaluation & Benchmarks

| Task | Status |
|---|---|
| Fertility score comparison | Pending |
| BLEU impact on downstream tasks | Pending |
| Inference speed benchmarks | Pending |
| Memory usage benchmarks | Pending |

---

## Phase 8: Packaging & Release

| Task | Status |
|---|---|
| PyPI package | Pending |
| Docs site (MkDocs) | Pending |
| CI/CD pipeline | Done (basic) |
| HuggingFace integration | Pending |

---

## Long-Term Goals

- **IndicToken Playground** — Web-based tokenizer visualization
- **HuggingFace Integration** — `IndicTokenizer` as a `PreTrainedTokenizer`
- **Model Hub** — Pre-trained tokenizer models for download
- **Research Partnerships** — AI4Bharat, AIIMS, IITs
