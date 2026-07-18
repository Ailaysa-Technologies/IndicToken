"""Sentence segmentation for Indic scripts.

TODO for contributors:
- Split on Devanagari danda (।) and double danda (॥)
- Split on standard punctuation (., !, ?)
- Handle abbreviations (श्री., डॉ., प्रो.) — don't split mid-abbreviation
- Handle mixed-script text
- Preserve character offsets for each sentence
- Support both word-level and subword-level tokenization
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class Sentence:
    """A single sentence extracted from a document."""

    text: str
    index: int
    start: int
    end: int
    tokens: List[str] = field(default_factory=list)


class SentenceSegmenter:
    """Split text into sentences for Indic and mixed scripts.

    TODO for contributors:
    - Implement danda-aware sentence splitting
    - Handle abbreviation edge cases
    - Return Sentence objects with correct offsets
    """

    def segment(self, text: str) -> List[Sentence]:
        """Return a list of Sentence objects."""
        # TODO: Implement
        raise NotImplementedError

    def segment_to_strings(self, text: str) -> List[str]:
        """Convenience: return plain strings instead of Sentence objects."""
        # TODO: Implement (trivial wrapper around segment)
        raise NotImplementedError
