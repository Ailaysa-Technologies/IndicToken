"""Text normalization pipeline for Indic scripts.

TODO for contributors:
- Unicode NFC / NFKC normalization
- Zero-width character stripping (ZWJ, ZWNJ, ZWS, FEFF)
- Indic-specific vowel sign / matra normalization
- Virama / halant standardization across scripts
- Nukta diacritic handling (optional merge of ligature variants)
- Indic digit → ASCII digit conversion
- Punctuation standardization (dandas, quotation marks)
- Language-specific normalization rules per script
- Whitespace cleanup
"""

from __future__ import annotations

import re
import unicodedata
from typing import Optional


class IndicNormalizer:
    """Normalize Indic-script text for downstream tokenization.

    The normalizer runs a pipeline of steps. Each step is a method that
    contributors can implement independently.

    Parameters
    ----------
    remove_nukta : bool
        Drop the nukta diacritic to merge ligature variants.
    normalize_virama : bool
        Standardize virama / halant usage.
    normalize_digits : bool
        Convert Indic digits to ASCII.
    """

    def __init__(
        self,
        *,
        remove_nukta: bool = False,
        normalize_virama: bool = True,
        normalize_digits: bool = False,
    ) -> None:
        self.remove_nukta = remove_nukta
        self.normalize_virama = normalize_virama
        self.normalize_digits = normalize_digits

    def normalize(self, text: str, *, language: Optional[str] = None) -> str:
        """Run the full normalization pipeline.

        Parameters
        ----------
        text : str
            Raw input text.
        language : str, optional
            ISO 639 code. When provided, language-specific rules apply.

        Returns
        -------
        str
            Normalized text.
        """
        # TODO: Implement pipeline steps in order:
        # 1. Unicode NFC normalization
        # 2. Strip zero-width characters
        # 3. Normalize whitespace
        # 4. Apply language-specific rules (if language is provided)
        # 5. Normalize digits (if enabled)
        raise NotImplementedError
