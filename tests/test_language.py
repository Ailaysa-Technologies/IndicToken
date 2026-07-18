"""Tests for language detection and metadata.

Language registry tests pass immediately.
Detection tests are xfail until implemented.
"""

import pytest

from indictoken.language import LanguageDetector, SUPPORTED_LANGUAGES, get_language


class TestSupportedLanguages:

    def test_registry_is_dict(self):
        assert isinstance(SUPPORTED_LANGUAGES, dict)

    @pytest.mark.xfail(reason="Languages not yet populated", strict=True)
    def test_has_hindi(self):
        hi = get_language("hi")
        assert hi is not None
        assert hi.name == "Hindi"

    @pytest.mark.xfail(reason="Languages not yet populated", strict=True)
    def test_has_23_languages(self):
        assert len(SUPPORTED_LANGUAGES) >= 23

    def test_unknown_returns_none(self):
        assert get_language("xx") is None


class TestLanguageDetector:

    @pytest.fixture
    def detector(self):
        return LanguageDetector()

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_detect_hindi(self, detector):
        lang = detector.detect("नमस्ते दुनिया")
        assert lang in ("hi", "mr", "ne", "sa")

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_detect_tamil(self, detector):
        lang = detector.detect("வணக்கம் உலகம்")
        assert lang == "ta"

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_detect_empty(self, detector):
        assert detector.detect("") is None

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_detect_script(self, detector):
        script = detector.detect_script("नमस्ते दुनिया")
        assert script == "Devanagari"
