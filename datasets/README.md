# IndicToken Datasets

This directory contains data collection scripts, metadata, and curated datasets
for training IndicToken.

## Directory Structure

```
datasets/
├── README.md              # This file
├── metadata.jsonl         # Registry of all collected datasets
├── hindi/                 # Per-language subdirectories
├── bengali/
├── tamil/
└── ...
```

## Dataset Schema

Each dataset entry in `metadata.jsonl` follows this format:

```json
{
  "language": "hi",
  "name": "Hindi Wikipedia Dump",
  "source": "https://dumps.wikimedia.org/hiwiki/",
  "license": "CC-BY-SA-4.0",
  "size_bytes": 524288000,
  "sentence_count": 3500000,
  "quality": "high",
  "added_by": "contributor-handle",
  "added_date": "2026-01-15"
}
```

## How to Contribute Data

1. Find an open-source text corpus in any Indic language.
2. Verify the license is compatible with Apache 2.0 distribution.
3. Write a cleaning script in `scripts/` (see existing scripts for patterns).
4. Add metadata to `metadata.jsonl`.
5. Submit a PR with the `dataset` label.

## Data Sources (Phase 1 Targets)

- [ ] Hindi Wikipedia
- [ ] Bengali Wikipedia
- [ ] Tamil Wikipedia
- [ ] Telugu Wikipedia
- [ ] Kannada Wikipedia
- [ ] Malayalam Wikipedia
- [ ] Gujarati Wikipedia
- [ ] Marathi Wikipedia
- [ ] Punjabi Wikipedia
- [ ] Odia Wikipedia
- [ ] Assamese Wikipedia
- [ ] Nepali Wikipedia
- [ ] Sanskrit Wikipedia
- [ ] Maithili Wikipedia
- [ ] Sindhi Wikipedia
- [ ] Urdu Wikipedia
- [ ] [IndicCorp](https://ai4bharat.iitm.ac.in/corpora)
- [ ] [FLORES-200](https://github.com/facebookresearch/flores)
- [ ] [OSCAR](https://oscar-project.org/)
- [ ] Samanantar Parallel Corpus
