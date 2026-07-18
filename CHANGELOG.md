# Changelog

All notable changes to IndicToken will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Project scaffold and repository structure
- Core Python package skeleton (`indictoken/`) with stubs:
  - `tokenizer.py` — `IndicTokenizer` and `TokenizationResult` (API defined, TODOs for implementation)
  - `normalize.py` — `IndicNormalizer` (API defined, TODOs for implementation)
  - `language.py` — `Language`, `LanguageDetector` (API defined, TODOs for implementation)
  - `sentence.py` — `SentenceSegmenter`, `Sentence` (API defined, TODOs for implementation)
  - `utils.py` — Shared utility stubs (API defined, TODOs for implementation)
- PyPI packaging via `pyproject.toml` (Hatchling)
- CI/CD pipeline with GitHub Actions
- Community governance, contributing guide, and code of conduct
- Issue templates (bug, feature, data contribution)
- PR template and CODEOWNERS
- Apache 2.0 License
- Roadmap with contribution-ready task breakdown
- Dataset collection scripts (scaffolding)
- Example scripts (ready to run once implemented)
- Test suite with xfail stubs defining expected behavior

### Not Yet Implemented
- All core module logic (`raise NotImplementedError` in each method)
- This is intentional — see [ROADMAP.md](ROADMAP.md) for how to contribute
