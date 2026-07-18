"""Language metadata and detection for Indic languages.

TODO for contributors:
- Populate SUPPORTED_LANGUAGES with all 22+ Scheduled Languages
- Implement LanguageDetector using Unicode script-range heuristics
- Handle mixed-script text (e.g., Hinglish)
- Add language-specific metadata (script family, character ranges)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Language:
    """Metadata for a single Indic language."""

    code: str
    name: str
    native_name: str
    script: str
    script_code: str

    def __repr__(self) -> str:
        return f"Language(code={self.code!r}, name={self.name!r})"


SUPPORTED_LANGUAGES: dict[str, Language] = {
    # TODO: Populate with all 22+ Scheduled Languages of India
    # Example entries:
    #
    # "hi": Language("hi", "Hindi", "हिन्दी", "Devanagari", "Deva"),
    # "bn": Language("bn", "Bengali", "বাংলা", "Eastern Nagari", "Beng"),
    # "ta": Language("ta", "Tamil", "தமிழ்", "Tamil", "Taml"),
    # "te": Language("te", "Telugu", "తెలుగు", "Telugu", "Telu"),
    # "kn": Language("kn", "Kannada", "ಕನ್ನಡ", "Kannada", "Knda"),
    # "ml": Language("ml", "Malayalam", "മലയാളം", "Malayalam", "Mlym"),
    # "gu": Language("gu", "Gujarati", "ગુજરાતી", "Gujarati", "Gujr"),
    # "mr": Language("mr", "Marathi", "मराठी", "Devanagari", "Deva"),
    # "pa": Language("pa", "Punjabi", "ਪੰਜਾਬੀ", "Gurmukhi", "Guru"),
    # "or": Language("or", "Odia", "ଓଡ଼ିଆ", "Odia", "Orya"),
    # "as": Language("as", "Assamese", "অসমীয়া", "Eastern Nagari", "Beng"),
    # "ne": Language("ne", "Nepali", "नेपाली", "Devanagari", "Deva"),
    # "sa": Language("sa", "Sanskrit", "संस्कृतम्", "Devanagari", "Deva"),
    # ... etc.
}


def get_language(code: str) -> Optional[Language]:
    """Look up a language by its ISO 639 code."""
    return SUPPORTED_LANGUAGES.get(code)


class LanguageDetector:
    """Detect the dominant Indic language in a piece of text.

    TODO for contributors:
    - Implement Unicode script-range counting to identify dominant script
    - Map scripts back to language codes (e.g., Devanagari → hi/mr/ne/sa)
    - Handle ambiguous scripts (Devanagari is shared by 8 languages)
    - Add confidence scores
    - Consider frequency-based disambiguation for Devanagari languages
    """

    def detect(self, text: str) -> Optional[str]:
        """Return the most likely ISO 639 language code, or None."""
        # TODO: Implement
        raise NotImplementedError

    def detect_script(self, text: str) -> Optional[str]:
        """Return the dominant Unicode script name for the text."""
        # TODO: Implement
        raise NotImplementedError
