"""Main tokenizer interface for IndicToken.

TODO for contributors:
- Build IndicTokenizer class as the primary public API
- Integrate normalizer, language detector, and sentence segmenter
- Implement word-level tokenization (whitespace + punctuation splitting)
- Handle Indic conjuncts (keep clusters together via virama detection)
- Support batch tokenization
- Support sentence-level tokenization
- Add TokenizationResult dataclass
- Handle mixed-script input gracefully
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class TokenizationResult:
    """Result container returned by IndicTokenizer.tokenize."""

    tokens: List[str]
    language: Optional[str] = None
    script: Optional[str] = None
    raw_text: str = ""

    def __len__(self) -> int:
        return len(self.tokens)

    def __iter__(self):
        return iter(self.tokens)

    def __repr__(self) -> str:
        return f"TokenizationResult(tokens={self.tokens!r}, language={self.language!r})"


class IndicTokenizer:
    """Unified tokenizer for 22+ Indian languages.

    Parameters
    ----------
    normalize : bool
        Run normalization before tokenization.
    language : str, optional
        Force a specific language. Auto-detect when None.
    remove_punctuation : bool
        Drop punctuation tokens.
    lowercase : bool
        Lowercase all tokens.
    """

    def __init__(
        self,
        *,
        normalize: bool = True,
        language: Optional[str] = None,
        remove_punctuation: bool = False,
        lowercase: bool = False,
    ) -> None:
        self._do_normalize = normalize
        self._forced_language = language
        self._remove_punct = remove_punctuation
        self._lowercase = lowercase
        # TODO: Initialize normalizer, detector, segmenter

    def tokenize(
        self,
        text: str,
        *,
        language: Optional[str] = None,
    ) -> TokenizationResult:
        """Tokenize text into a list of word / sub-word tokens.

        Parameters
        ----------
        text : str
            Input text.
        language : str, optional
            Override language for this call.

        Returns
        -------
        TokenizationResult
        """
        # TODO: Implement full pipeline:
        # 1. Detect language (if not provided)
        # 2. Normalize text
        # 3. Word-level tokenization
        # 4. Filter punctuation (if enabled)
        # 5. Lowercase (if enabled)
        # 6. Return TokenizationResult
        raise NotImplementedError

    def tokenize_batch(
        self,
        texts: List[str],
        *,
        language: Optional[str] = None,
    ) -> List[TokenizationResult]:
        """Tokenize a list of texts."""
        # TODO: Implement (map tokenize over list)
        raise NotImplementedError

    def tokenize_sentences(
        self,
        text: str,
        *,
        language: Optional[str] = None,
    ) -> List[TokenizationResult]:
        """Segment into sentences, then tokenize each."""
        # TODO: Implement using SentenceSegmenter
        raise NotImplementedError
