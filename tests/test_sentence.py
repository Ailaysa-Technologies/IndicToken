"""Tests for sentence segmentation.

Currently xfail — defines expected behavior for contributors to implement.
"""

import pytest

from indictoken.sentence import SentenceSegmenter


class TestSentenceSegmenter:

    @pytest.fixture
    def segmenter(self):
        return SentenceSegmenter()

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_danda_separation(self, segmenter):
        sentences = segmenter.segment_to_strings("नमस्ते। आप कैसे हैं?")
        assert len(sentences) == 2

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_question_mark(self, segmenter):
        sentences = segmenter.segment_to_strings("क्या हाल है? सब ठीक है।")
        assert len(sentences) == 2

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_single_sentence(self, segmenter):
        sentences = segmenter.segment_to_strings("नमस्ते दुनिया")
        assert len(sentences) == 1

    @pytest.mark.xfail(reason="Not yet implemented", strict=True)
    def test_sentence_objects(self, segmenter):
        result = segmenter.segment("एक। दो। तीन।")
        assert len(result) == 3
        assert result[0].index == 0
