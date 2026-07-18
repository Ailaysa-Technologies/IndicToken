"""Tests for the core IndicTokenizer.

These tests define the expected behavior once implemented.
Currently marked as xfail since the package is in stub phase.
"""

import pytest

from indictoken.tokenizer import IndicTokenizer, TokenizationResult


class TestIndicTokenizer:

    @pytest.fixture
    def tokenizer(self):
        return IndicTokenizer()

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_hindi_tokenization(self, tokenizer):
        result = tokenizer.tokenize("नमस्ते आप कैसे हैं", language="hi")
        assert len(result.tokens) > 0
        assert result.language == "hi"
        assert "नमस्ते" in result.tokens

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_bengali_tokenization(self, tokenizer):
        result = tokenizer.tokenize("নমস্কার আপনি কেমন আছেন", language="bn")
        assert len(result.tokens) > 0
        assert result.language == "bn"

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_tamil_tokenization(self, tokenizer):
        result = tokenizer.tokenize("வணக்கம் எப்படி இருக்கிறீர்கள்", language="ta")
        assert len(result.tokens) > 0
        assert result.language == "ta"

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_auto_detect_language(self, tokenizer):
        result = tokenizer.tokenize("नमस्ते दुनिया")
        assert result.language is not None

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_batch_tokenization(self, tokenizer):
        texts = ["नमस्ते", "अलविदा"]
        results = tokenizer.tokenize_batch(texts)
        assert len(results) == 2

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_sentence_tokenization(self, tokenizer):
        results = tokenizer.tokenize_sentences("नमस्ते। आप कैसे हैं?", language="hi")
        assert len(results) >= 2


class TestTokenizationResult:
    """Tests for the result container — these pass immediately."""

    def test_len(self):
        result = TokenizationResult(tokens=["a", "b", "c"])
        assert len(result) == 3

    def test_iter(self):
        result = TokenizationResult(tokens=["a", "b"])
        assert list(result) == ["a", "b"]

    def test_repr(self):
        result = TokenizationResult(tokens=["hello"], language="hi")
        assert "hi" in repr(result)
