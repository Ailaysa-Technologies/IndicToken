"""Tests for the IndicNormalizer.

Currently xfail — defines expected behavior for contributors to implement.
"""

import pytest

from indictoken.normalize import IndicNormalizer


class TestIndicNormalizer:

    @pytest.fixture
    def normalizer(self):
        return IndicNormalizer()

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_nfc_normalization(self, normalizer):
        result = normalizer.normalize("\u0928\u093e\u092e\u0938\u094d\u0924\u0947")
        assert isinstance(result, str)

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_strip_zero_width(self, normalizer):
        text = "नमस\u200dते"
        result = normalizer.normalize(text)
        assert "\u200d" not in result

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_whitespace_normalization(self, normalizer):
        text = "नमस्ते   दुनिया"
        result = normalizer.normalize(text)
        assert "   " not in result

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_digit_normalization(self):
        normalizer = IndicNormalizer(normalize_digits=True)
        result = normalizer.normalize("१२३४५", language="hi")
        assert result == "12345"

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_devanagari_specific(self, normalizer):
        result = normalizer.normalize("नमस्ते", language="hi")
        assert isinstance(result, str)
