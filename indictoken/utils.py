"""Shared utilities for IndicToken.

TODO for contributors:
- Character classification helpers (is_indic_char, is_virama, is_vowel_sign)
- Consonant cluster / conjunct detection
- Unicode block range tables for all Indic scripts
- Word boundary detection
- Punctuation classification (including dandas)
"""

from __future__ import annotations

from typing import List, Optional


def is_indic_char(ch: str) -> bool:
    """Return True if ch belongs to any Indic Unicode block."""
    # TODO: Implement using Unicode block ranges
    raise NotImplementedError


def is_virama(ch: str) -> bool:
    """Return True if ch is a virama / halant in any Indic script."""
    # TODO: Implement — check against virama codepoints for each script
    raise NotImplementedError


def is_vowel_sign(ch: str) -> bool:
    """Return True if ch is a vowel sign (matra)."""
    # TODO: Implement
    raise NotImplementedError


def has_consonant_cluster(text: str) -> bool:
    """Return True if text contains a conjunct (consonant + virama + consonant)."""
    # TODO: Implement
    raise NotImplementedError


def word_boundaries(text: str) -> List[tuple[int, int]]:
    """Return (start, end) pairs for whitespace-delimited tokens."""
    # TODO: Implement
    raise NotImplementedError


def is_punctuation(ch: str) -> bool:
    """Return True if ch is punctuation (including Indic dandas)."""
    # TODO: Implement — include U+0964 (danda) and U+0965 (double danda)
    raise NotImplementedError
